import requests
import base64
import contextvars
import time
import zipfile
import io
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
import sentry_sdk
from config import IS_ISOLATED_LAMBDA
from downloadViaZip import fetch_repo_zip
from fileBlacklists import is_blacklisted_file, is_unused_by_checkov
from git_cli import sparse_clone_and_extract
from logger import logger as LOG

# Non-sensitive fields that decide whether a sparse clone runs. Logged to debug
# why it does/doesn't trigger. Tokens, JWTs and tokenized git URLs are excluded.
_SPARSE_CLONE_DEBUG_FIELDS = [
    "scm_type",
    "repo_id",
    "scan_id",
    "commit_sha",
    "start_commit_sha",
    "previous_scan_commit_sha",
    "codequality_github_sparse_clone",
    "codequality_bitbucket_sparse_clone",
    "codequality_gitlab_sparse_clone",
    "codequality_azure_sparse_clone",
    "use_zip_downloader",
]


def download_repository_specific_files_for_start_and_end_commits(params: dict) -> bytes:
    debug_fields = {key: params.get(key) for key in _SPARSE_CLONE_DEBUG_FIELDS}
    # scm_repo_url embeds a token, so only log whether it's present.
    debug_fields["has_scm_repo_url"] = bool(params.get("scm_repo_url"))
    LOG.info("sparse clone debug fields: %s, is_isolated_lambda=%s", debug_fields, IS_ISOLATED_LAMBDA)

    sparse_clone_error = None

    # Azure DevOps in isolated mode: use sparse clone with early return
    if (params.get("scm_type") == "azure_devops"
            and params.get("previous_scan_commit_sha")
            and IS_ISOLATED_LAMBDA == "1"):
        try:
            start_commit_files, end_commit_files = _download_via_sparse_clone(params)
            return _merge_start_and_end_commit_zips(start_commit_files, end_commit_files)
        except Exception as e:
            LOG.error("Error during sparse clone, falling back to API download without line-filtering mode: %s", str(e))
            sparse_clone_error = e

    # GitHub in isolated mode with feature flag: use sparse clone
    if (params.get("scm_type") == "github"
            and params.get("scm_repo_url")
            and params.get("codequality_github_sparse_clone")
            and IS_ISOLATED_LAMBDA == "1"):
        try:
            start_commit_files, end_commit_files = _download_via_sparse_clone(params)
            return _merge_start_and_end_commit_zips(start_commit_files, end_commit_files)
        except Exception as e:
            LOG.error("Error during GitHub sparse clone, falling back to API download without line-filtering mode: %s", str(e))
            sparse_clone_error = e

    # Bitbucket in isolated mode with feature flag: use sparse clone
    if (params.get("scm_type") == "bitbucket"
            and params.get("scm_repo_url")
            and params.get("codequality_bitbucket_sparse_clone")
            and IS_ISOLATED_LAMBDA == "1"):
        try:
            start_commit_files, end_commit_files = _download_via_sparse_clone(params)
            return _merge_start_and_end_commit_zips(start_commit_files, end_commit_files)
        except Exception as e:
            LOG.error("Error during Bitbucket sparse clone, falling back to API download without line-filtering mode: %s", str(e))
            sparse_clone_error = e

    # GitLab in isolated mode with feature flag: use sparse clone
    if (params.get("scm_type") == "gitlab"
            and params.get("scm_repo_url")
            and params.get("codequality_gitlab_sparse_clone")
            and IS_ISOLATED_LAMBDA == "1"):
        try:
            start_commit_files, end_commit_files = _download_via_sparse_clone(params)
            return _merge_start_and_end_commit_zips(start_commit_files, end_commit_files)
        except Exception as e:
            LOG.error("Error during GitLab sparse clone, falling back to API download without line-filtering mode: %s", str(e))
            sparse_clone_error = e

    start_commit_files = end_commit_files = None
    try:
        start_commit_files, end_commit_files = _download_start_and_end_commit_files_via_api(params)
    except Exception:
        if sparse_clone_error is not None:
            _report_if_sparse_clone_and_fallback_failed(params, None, None)
        raise

    if sparse_clone_error is not None:
        _report_if_sparse_clone_and_fallback_failed(params, start_commit_files, end_commit_files)

    return _merge_start_and_end_commit_zips(start_commit_files, end_commit_files)


def _download_start_and_end_commit_files_via_api(params: dict):
    """Download start and end commit files in parallel via API."""
    with ThreadPoolExecutor(max_workers=2) as executor:
        start_future = executor.submit(
            contextvars.copy_context().run,
            download_repository_specific_files, params, params["start_commit_sha"],
            files=params.get("changed_files_for_start_commit", None),
        )
        end_future = executor.submit(
            contextvars.copy_context().run,
            download_repository_specific_files, params, params["commit_sha"],
            files=params.get("changed_files_for_end_commit", None),
        )
        start_commit_files = start_future.result()
        end_commit_files = end_future.result()
        return start_commit_files, end_commit_files


def _merge_start_and_end_commit_zips(start_commit_files: bytes, end_commit_files: bytes) -> bytes:
    # let's make sure all start commit files are in /aikido_compare_startcommit folder and all end commit files are in /aikido_compare_endcommit folder
    # we're just adding 2 subdirectories to detect it's a compare for later on

    merged_zip_buffer = io.BytesIO()
    with zipfile.ZipFile(merged_zip_buffer, "w", zipfile.ZIP_DEFLATED) as zipf:
        with zipfile.ZipFile(io.BytesIO(start_commit_files), "r") as start_commit_zip:
            for file in start_commit_zip.filelist:
                zipf.writestr(f"aikido_compare_startcommit/{file.filename}", start_commit_zip.read(file.filename))
        with zipfile.ZipFile(io.BytesIO(end_commit_files), "r") as end_commit_zip:
            for file in end_commit_zip.filelist:
                zipf.writestr(f"aikido_compare_endcommit/{file.filename}", end_commit_zip.read(file.filename))
                if file.filename == ".aikido":
                    zipf.writestr(".aikido", end_commit_zip.read(file.filename))

    merged_zip_buffer.seek(0)
    return merged_zip_buffer.read()


def _expected_non_aikido_files(params: dict) -> list:
    """Files we expect the API fallback to download. .aikido is optional and excluded."""
    start = params.get("changed_files_for_start_commit")
    end = params.get("changed_files_for_end_commit")
    fallback = params.get("changed_files") or []
    if start is None:
        start = fallback
    if end is None:
        end = fallback

    expected = []
    seen = set()
    for path in list(start or []) + list(end or []):
        if path in seen or path == ".aikido" or is_blacklisted_file(path):
            continue
        seen.add(path)
        expected.append(path)
    return expected


def _non_aikido_files_in_zip(zip_bytes) -> list:
    if not zip_bytes:
        return []
    try:
        with zipfile.ZipFile(io.BytesIO(zip_bytes), "r") as zf:
            names = []
            for info in zf.infolist():
                if info.is_dir():
                    continue
                name = info.filename
                if name == ".aikido" or name.endswith("/.aikido"):
                    continue
                names.append(name)
            return names
    except (zipfile.BadZipFile, ValueError):
        return []


def _report_if_sparse_clone_and_fallback_failed(params: dict, start_zip, end_zip) -> None:
    expected = _expected_non_aikido_files(params)
    if not expected:
        return

    downloaded = _non_aikido_files_in_zip(start_zip) + _non_aikido_files_in_zip(end_zip)
    if downloaded:
        return

    LOG.error(
        "Sparse clone and API fallback both failed to download any files (expected %d non-.aikido file(s))",
        len(expected),
    )
    # Do not attach git stderr: it can embed the tokenized remote URL.
    with sentry_sdk.push_scope() as scope:
        scope.set_tag("scm_type", params.get("scm_type") or "")
        scope.set_extra("repo_id", params.get("repo_id"))
        scope.set_extra("scan_id", params.get("scan_id"))
        scope.set_extra("expected_file_count", len(expected))
        sentry_sdk.capture_exception(
            RuntimeError("Sparse clone and API fallback both failed to download any files")
        )


def download_repository_specific_files(params: dict, commit_sha: str, files=None) -> bytes:
    # log which commit we're downloading
    print(f"Downloading files for commit {commit_sha}")

    changed_files = files
    if files is None:
        changed_files = params.get("changed_files", [])

    # always add .aikido file to the list of files to download
    if ".aikido" not in changed_files:
        changed_files.append(".aikido")

    use_zip_downloader = params.get("use_zip_downloader", False)
    if use_zip_downloader:
        LOG.info("use zip downloader")

        repo_zip = fetch_repo_zip(params, commit_sha, files)
        if repo_zip is not None:
            LOG.info("zip downloader succeeded")
            return repo_zip

    return fetch_multiple_files_zip(
        params["scm_read_token"],
        commit_sha,
        changed_files,
        params["scm_type"],
        params["scm_repo_uid"],
        params["scm_org_id"],
        params["scm_org_name"],
        params["scm_repository_name"],
        params["api_base_url"],
        params["scanners"]
    )


def fetch_multiple_files_zip(git_secret: str, commit_sha: str, files: list, scm_type: str, scm_repo_uid: str,
                             scm_org_id: str, scm_org_name: str, scm_repo_name: str, api_base_url: str, scanners: list) -> bytes:
    print("fetchMultipeFilesZip")

    only_checkov = False
    if "checkov" in scanners and len(scanners) == 1:
        only_checkov = True

    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zipf:
        for file_path in files:
            if is_blacklisted_file(file_path):
                # not relevant for results, so don't download
                print(f"Skipping blacklisted file {file_path}")
                continue

            if only_checkov and is_unused_by_checkov(file_path):
                # not relevant for results, so don't download
                print(f"Skipping blacklisted file for checkov {file_path}")
                continue

            LOG.info(f"Downloading file \"{file_path}\" for commit \"{commit_sha}\"")

            content = with_retry_on_error(lambda: fetch_file_content(
                git_secret, commit_sha, file_path, scm_type, scm_repo_uid,
                scm_org_id, scm_org_name, scm_repo_name, api_base_url
            ), ignore_http_404=True)
            if content:
                zipf.writestr(file_path, content)

    zip_buffer.seek(0)
    return zip_buffer.read()


def fetch_file_content(git_secret: str, commit_sha: str, file_path: str, scm_type: str, scm_repo_uid: str,
                       scm_org_id: str, scm_org_name: str, scm_repo_name: str, api_base_url: str) -> bytes:
    if scm_type == "github":
        return github_get_repo_contents_for_ref(git_secret, scm_org_name, scm_repo_name, file_path, commit_sha)
    if scm_type == "github_server":
        return github_server_get_repo_contents_for_ref(git_secret, api_base_url, scm_org_name, scm_repo_name, file_path, commit_sha)
    if scm_type in ["gitlab", "gitlab_server"]:
        return gitlab_get_repo_contents_for_ref(git_secret, api_base_url, scm_repo_uid, file_path, commit_sha)
    if scm_type == "bitbucket":
        return bitbucket_get_repo_contents_for_ref(git_secret, scm_org_id, scm_repo_uid, file_path, commit_sha)
    if scm_type == "bitbucket_server":
        return bitbucket_server_get_repo_contents_for_ref(git_secret, api_base_url, scm_org_id, scm_repo_uid, file_path, commit_sha)
    if scm_type == "azure_devops":
        return azuredevops_get_repo_contents_for_ref(git_secret, api_base_url, scm_repo_uid, file_path, commit_sha)
    raise ValueError("Unknown SCM type")


def github_get_repo_contents_for_ref(access_token: str, scm_org_name: str, scm_repo_name: str, file_path: str, ref: str) -> bytes:
    headers = {
        "Accept": "application/vnd.github.raw",
        "User-Agent": "AikidoApp",
        "Authorization": f"Bearer {access_token}"
    }

    sanitized_org_name = urllib.parse.quote(scm_org_name, safe='')
    sanitized_repo_name = urllib.parse.quote(scm_repo_name, safe='')
    sanitized_file_path = urllib.parse.quote(file_path, safe='')

    url = f"https://api.github.com/repos/{sanitized_org_name}/{sanitized_repo_name}/contents/{sanitized_file_path}"

    response = requests.get(url, headers=headers, params={"ref": ref})
    response.raise_for_status()
    return response.content


def github_server_get_repo_contents_for_ref(access_token: str, base_url: str, scm_org_name: str, scm_repo_name: str, file_path: str, ref: str) -> bytes:
    headers = {
        "Accept": "application/vnd.github.raw",
        "User-Agent": "AikidoApp",
        "Authorization": f"Bearer {access_token}"
    }

    sanitized_org_name = urllib.parse.quote(scm_org_name, safe='')
    sanitized_repo_name = urllib.parse.quote(scm_repo_name, safe='')
    sanitized_file_path = urllib.parse.quote(file_path, safe='')

    url = f"{base_url}/repos/{sanitized_org_name}/{sanitized_repo_name}/contents/{sanitized_file_path}"

    response = requests.get(url, headers=headers, params={"ref": ref})
    response.raise_for_status()
    return response.content


def gitlab_get_repo_contents_for_ref(access_token: str, gitlab_base_url: str, scm_repo_uid: str, file_path: str, ref: str) -> bytes:
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {access_token}"
    }

    sanitized_project_id = urllib.parse.quote(scm_repo_uid, safe='')
    sanitized_file_path = urllib.parse.quote(file_path, safe='')

    url = f"{gitlab_base_url}/api/v4/projects/{sanitized_project_id}/repository/files/{sanitized_file_path}"

    response = requests.get(url, headers=headers, params={"ref": ref})
    response.raise_for_status()
    return base64.b64decode(response.json().get("content", ""))


def bitbucket_get_repo_contents_for_ref(access_token: str, scm_org_id: str, scm_repo_uid: str, file_path: str, ref: str) -> bytes:
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {access_token}"
    }

    sanitized_org_id = urllib.parse.quote(scm_org_id, safe='')
    sanitized_repo_uid = urllib.parse.quote(scm_repo_uid, safe='')

    url = f"https://api.bitbucket.org/2.0/repositories/{sanitized_org_id}/{sanitized_repo_uid}/src/{ref}/{file_path}"

    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.content


def bitbucket_server_get_repo_contents_for_ref(access_token: str, base_url: str, scm_org_id: str, scm_repo_uid: str, file_path: str, ref: str) -> bytes:
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {access_token}"
    }

    sanitized_project_key = urllib.parse.quote(scm_org_id, safe='')
    sanitized_repo_slug = urllib.parse.quote(scm_repo_uid.split("/")[1], safe='')
    # keep slashes so the file path is treated as real URL path segments (unlike gitlab)
    sanitized_file_path = urllib.parse.quote(file_path, safe='/')

    url = f"{base_url}/rest/api/1.0/projects/{sanitized_project_key}/repos/{sanitized_repo_slug}/raw/{sanitized_file_path}"

    response = requests.get(url, headers=headers, params={"at": ref})
    response.raise_for_status()
    return response.content


def azuredevops_get_repo_contents_for_ref(access_token: str, devops_base_url: str, scm_repo_uid: str, file_path: str, ref: str) -> bytes:
    encoded_token = base64.b64encode(f":{access_token}".encode()).decode()
    headers = {
        "Accept": "text/plain",
        "Authorization": f"Basic {encoded_token}"
    }
    params = {
        "path": file_path,
        "api-version": "7.0",
        "include_content": "true",
        "versionDescriptor.version": ref,
        "versionDescriptor.versionType": "commit"
    }

    sanitized_repo_id = urllib.parse.quote(scm_repo_uid, safe='')

    url = f"{devops_base_url}/_apis/git/repositories/{sanitized_repo_id}/items"

    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    return response.content


def with_retry_on_error(func, max_attempts: int = 8, backoff_ms: int = 2000, ignore_http_404: bool = False):
    attempts = 0
    while attempts < max_attempts:
        try:
            print(f"Attempt {attempts + 1}")
            return func()
        except Exception as e:
            print(f"HTTP error: {e}")
            if ignore_http_404 and isinstance(e, requests.HTTPError) and e.response is not None and e.response.status_code == 404:
                return None  # Don't retry on 404, just return None
            attempts += 1
            if attempts == max_attempts:
                raise

            # sleep exponentially longer between attempts
            sleep_time_ms = backoff_ms * (2 * (attempts-1))  # 2000, 4000, 6000, 8000, ...
            sleep_time_seconds = sleep_time_ms / 1000
            print(f"Sleeping for {sleep_time_seconds} s")
            time.sleep(sleep_time_ms / 1000)


def _download_via_sparse_clone(params: dict) -> tuple:
    """Azure DevOps: blobless clone + sparse checkout for specific files only."""

    start_files = list(params.get("changed_files_for_start_commit") or [])
    end_files = list(params.get("changed_files_for_end_commit") or [])

    # Always include .aikido
    for flist in [start_files, end_files]:
        if ".aikido" not in flist:
            flist.append(".aikido")

    start_files = [f for f in start_files if not is_blacklisted_file(f)]
    end_files = [f for f in end_files if not is_blacklisted_file(f)]

    git_url = params.get("scm_repo_url")
    # On the first scan there is no previous_scan_commit_sha yet; fall back to
    # start_commit_sha so the diff covers all lines changed in this PR.
    prev_scan_sha = params.get("previous_scan_commit_sha") or params["start_commit_sha"]
    # This function will do the following:
    # 1) Do a sparse checkout (limited file set including history since start_commit)
    # 2) Zip both start_commit and end_commit
    # 3) Compare prev_sha vs end_commit_sha for code quality line filtering
    result = sparse_clone_and_extract(
        git_url=git_url,
        start_sha=params["start_commit_sha"],
        end_sha=params["commit_sha"],
        prev_scan_sha=prev_scan_sha,
        start_files=start_files,
        end_files=end_files,
    )

    params["added_lines_since_latest_scan"] = result["added_lines"]
    LOG.info("Computed added_lines via sparse clone diff (%d files)", len(result["added_lines"]))

    return result["start_zip"], result["end_zip"]
