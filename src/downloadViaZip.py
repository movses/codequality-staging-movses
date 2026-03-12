import io
import json
import requests
import zipfile
from fileBlacklists import is_blacklisted_file
from logger import logger as LOG


def fetch_repo_zip(params: dict, commit_sha: str, files: list):
    print("fetch_repo_zip requested for commit %s", commit_sha)

    if params.get("scm_repo_download_url", None) is None:
        print("fetch_repo_zip no scm_repo_download_url found, returning None")
        return None

    print("fetch_repo_zip started for commit %s", commit_sha)
    try:
        scm_repo_zip = download_repo_zip_from_scm_provider(params, commit_sha)
        if scm_repo_zip is None:
            return None

        print(f"fetch_repo_zip for commit {commit_sha} succeeded!")

        print(f"fetch_repo_zip for commit {commit_sha} extracting relevant files")
        scm_repo_zip = extract_relevant_files_from_zip(scm_repo_zip, files)

        return scm_repo_zip
    except Exception as e:
        LOG.error(f"fetch_repo_zip for commit {commit_sha} failed: {e}")
        return None


def download_repo_zip_from_scm_provider(params: dict, commit_sha: str) -> bytes:
    scm_type = params.get("scm_type", "")
    if scm_type == "github":
        return download_repo_zip_from_github(params, commit_sha)

    print(f"fetch_repo_zip not possible yet for {scm_type}")

    return None


def download_repo_zip_from_github(params: dict, commit_sha: str) -> bytes:
    download_url = replace_commit_sha_in_download_url(
        params.get("scm_repo_download_url"), params.get("commit_sha"), commit_sha
    )
    authorization_token = params.get("scm_read_token", None)

    headers = {
        "Accept": "application/vnd.github.raw",
        "User-Agent": "AikidoApp",
    }

    if authorization_token is not None:
        headers["Authorization"] = f"Bearer {authorization_token}"

    return generic_zip_downloader(download_url, headers)


# this function knows how to download a zip file as a stream from a given url and return the bytes of the zip file
def generic_zip_downloader(download_url: str, headers: dict) -> bytes:
    print(f"Streaming zip download from {download_url}")

    STREAM_CHUNK_SIZE = 8192

    response = requests.get(download_url, headers=headers, stream=True, timeout=300)
    response.raise_for_status()

    zip_buffer = io.BytesIO()
    for chunk in response.iter_content(chunk_size=STREAM_CHUNK_SIZE):
        zip_buffer.write(chunk)

    zip_buffer.seek(0)
    return zip_buffer.read()


# this function extracts the relevant files from the zip buffer and returns a new zip buffer with only the relevant files
def extract_relevant_files_from_zip(zip_buffer: bytes, files: list) -> bytes:
    keep_files = filter_relevant_files(files)
    print(
        f"fetch_repo_zip keeping {len(keep_files)} files: {json.dumps(keep_files)}"
    )

    keep_files_set = set(keep_files)  # create a set for faster lookup

    input_buffer = io.BytesIO(zip_buffer)
    output_buffer = io.BytesIO()

    with zipfile.ZipFile(input_buffer, "r") as zin, zipfile.ZipFile(
        output_buffer, "w", compression=zipfile.ZIP_DEFLATED
    ) as zout:

        root_prefix = detect_zip_root_prefix(zin)

        for info in zin.infolist():
            if info.is_dir():
                continue
            relative_name = strip_prefix(info.filename, root_prefix)
            if relative_name in keep_files_set:
                with zin.open(info) as src:
                    zout.writestr(relative_name, src.read())

    output_buffer.seek(0)  # set pointer to beginning of buffer
    return output_buffer.read()  # return the bytes of the buffer


# the zip is downloaded, usually with a fixed prefix path containing the repo name
# this function detects the root prefix of the zip file so they can be stripped from the file paths
def detect_zip_root_prefix(zf: zipfile.ZipFile) -> str:
    """Detect a common root directory prefix in the zip (e.g. 'org-repo-sha/')."""
    names = zf.namelist()
    if not names:
        return ""
    first = names[0]
    if "/" in first:
        candidate = first.split("/")[0] + "/"
        if all(name.startswith(candidate) for name in names):
            return candidate
    return ""


def strip_prefix(filename: str, prefix: str) -> str:
    if prefix and filename.startswith(prefix):
        return filename[len(prefix) :]
    return filename


# this function replaces the commit sha in the scm_repo_download_url which is always the end_commit_sha
# and replaces that commit sha with the one we really need
def replace_commit_sha_in_download_url(
    download_url: str, original_commit_sha: str, commit_sha: str
) -> str:
    return download_url.replace(original_commit_sha, commit_sha)


# this function filters out any irrelevant files from the provided list of files
def filter_relevant_files(files: list) -> list:
    relevant_files = []

    for file in files:
        if is_blacklisted_file(file):
            continue

        relevant_files.append(file)

    return relevant_files
