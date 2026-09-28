#!/usr/bin/env bash
set -euo pipefail

TARGETS=(
  "lambda-sast-iac|Dockerfile"
  "lambda-sast-opengrep|spotbugs.Dockerfile"
)

case "${CIRCLE_TAG}" in
  onprem-dev-v*) BUCKET=aikido-box-releases-staging ;;
  onprem-prod-v*) BUCKET=aikido-box-releases ;;
  *) echo "Unsupported release tag: ${CIRCLE_TAG}" >&2; exit 1 ;;
esac

AWS_PROFILE=${AWS_PROFILE:-s3-releases}
BUILT_AT=$(date -u +%Y-%m-%dT%H:%M:%SZ)

exists() {
  local output
  if output=$(aws s3api head-object --bucket "${BUCKET}" --key "$1" --profile "${AWS_PROFILE}" 2>&1); then
    return 0
  fi
  # Release roles have no s3:ListBucket, so S3 answers 403 for a missing key; uploads stay conditional.
  if [[ "${output}" == *"Not Found"* || "${output}" == *"(404)"* || "${output}" == *"(403)"* ]]; then
    return 1
  fi
  echo "Failed to query s3://${BUCKET}/$1: ${output}" >&2
  exit 1
}

refuse_prod_overwrite() {
  [[ "${CIRCLE_TAG}" != onprem-prod-v* ]] && return
  for key in "$@"; do
    if exists "${key}"; then
      echo "Refusing to overwrite prod artifact: s3://${BUCKET}/${key}" >&2
      exit 1
    fi
  done
}

for spec in "${TARGETS[@]}"; do
  IFS='|' read -r component dockerfile <<<"${spec}"
  if [[ -n "${ONPREM_COMPONENT:-}" && "${ONPREM_COMPONENT}" != "${component}" ]]; then
    continue
  fi

  directory="/tmp/onprem-release/${component}"
  image_tag="aikido/${component}:${CIRCLE_SHA1}"
  image_key="images/${component}/commits/${CIRCLE_SHA1}/image.tar.gz"
  commit_key="images/${component}/commits/${CIRCLE_SHA1}/image.json"
  tag_key="images/${component}/tags/${CIRCLE_TAG}/image.json"
  mkdir -p "${directory}"

  if exists "${commit_key}"; then
    aws s3 cp "s3://${BUCKET}/${commit_key}" "${directory}/commit.json" --profile "${AWS_PROFILE}"
    image_key=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["image_key"])' "${directory}/commit.json")
    exists "${image_key}" || { echo "Missing image for ${commit_key}: ${image_key}" >&2; exit 1; }
  else
    refuse_prod_overwrite "${image_key}" "${commit_key}"
    BUILDX_GIT_INFO=false docker build --platform=linux/amd64 -f "${dockerfile}" -t "${image_tag}" .
    docker save "${image_tag}" | gzip -6 > "${directory}/image.tar.gz"
    image_sha=$(sha256sum "${directory}/image.tar.gz" | awk '{print $1}')
    image_size=$(stat -c%s "${directory}/image.tar.gz")
    image_key="images/${component}/commits/${CIRCLE_SHA1}/${image_sha}/image.tar.gz"
    DIRECTORY="${directory}" BUILT_AT="${BUILT_AT}" COMPONENT="${component}" IMAGE_TAG="${image_tag}" IMAGE_KEY="${image_key}" IMAGE_SHA="${image_sha}" IMAGE_SIZE="${image_size}" python3 - <<'PY'
import json
import os
from pathlib import Path

data = {
    "schema_version": 1,
    "component": os.environ["COMPONENT"],
    "source_commit": os.environ["CIRCLE_SHA1"],
    "image_tag": os.environ["IMAGE_TAG"],
    "image_key": os.environ["IMAGE_KEY"],
    "image_size_bytes": int(os.environ["IMAGE_SIZE"]),
    "image_sha256": "sha256:" + os.environ["IMAGE_SHA"],
    "built_at": os.environ["BUILT_AT"],
    "built_by": "circleci",
    "build_id": os.environ.get("CIRCLE_BUILD_URL", "unknown"),
    "platform": "linux/amd64",
    "source_repo": os.environ.get("CIRCLE_PROJECT_REPONAME", ""),
    "source_path": ".",
}
Path(os.environ["DIRECTORY"] + "/commit.json").write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
PY
    aws s3 cp "${directory}/image.tar.gz" "s3://${BUCKET}/${image_key}" --profile "${AWS_PROFILE}" --content-type application/gzip --metadata "image-sha256=${image_sha},source-commit=${CIRCLE_SHA1}"
    aws s3api put-object --bucket "${BUCKET}" --key "${commit_key}" --body "${directory}/commit.json" --profile "${AWS_PROFILE}" --content-type application/json --if-none-match "*"
  fi

  refuse_prod_overwrite "${tag_key}"
  DIRECTORY="${directory}" TAG="${CIRCLE_TAG}" BUILT_AT="${BUILT_AT}" COMMIT_KEY="${commit_key}" python3 - <<'PY'
import json
import os
from pathlib import Path

directory = Path(os.environ["DIRECTORY"])
data = json.loads((directory / "commit.json").read_text())
data.update({
    "git_tag": os.environ["TAG"],
    "tagged_at": os.environ["BUILT_AT"],
    "tag_build_id": os.environ.get("CIRCLE_BUILD_URL", "unknown"),
    "commit_metadata_key": os.environ["COMMIT_KEY"],
})
(directory / "tag.json").write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
PY
  tag_condition=()
  if [[ "${CIRCLE_TAG}" == onprem-prod-v* ]]; then tag_condition=(--if-none-match "*"); fi
  aws s3api put-object --bucket "${BUCKET}" --key "${tag_key}" --body "${directory}/tag.json" --profile "${AWS_PROFILE}" --content-type application/json "${tag_condition[@]}"
  echo "Published ${component} for ${CIRCLE_TAG}"
done
