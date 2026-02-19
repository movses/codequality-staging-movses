import requests
import base64
import time
import zipfile
import io
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from fileBlacklists import is_blacklisted_file, is_unused_by_checkov
from logger import logger as LOG

MAX_CONCURRENT_DOWNLOADS = 10


def download_repository_specific_files_for_start_and_end_commits(params: dict) -> bytes:
    # Download start and end commit files in parallel
    with ThreadPoolExecutor(max_workers=2) as executor:
        start_future = executor.submit(
            download_repository_specific_files, params, params["start_commit_sha"],
            files=params.get("changed_files_for_start_commit", None),
        )
        end_future = executor.submit(
            download_repository_specific_files, params, params["commit_sha"],
            files=params.get("changed_files_for_end_commit", None),
        )
        start_commit_files = start_future.result()
        end_commit_files = end_future.result()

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


def download_repository_specific_files(params: dict, commit_sha: str, files=None) -> bytes:
    # log which commit we're downloading
    print(f"Downloading files for commit {commit_sha}")

    changed_files = files
    if files is None:
        changed_files = params.get("changed_files", [])

    # always add .aikido file to the list of files to download
    if ".aikido" not in changed_files:
        changed_files.append(".aikido")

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


def _download_single_file(git_secret, commit_sha, file_path, scm_type, scm_repo_uid,
                          scm_org_id, scm_org_name, scm_repo_name, api_base_url):
    """Download a single file with retry logic. Returns (file_path, content) tuple."""
    LOG.info(f"Downloading file \"{file_path}\" for commit \"{commit_sha}\"")
    content = with_retry_on_error(lambda: fetch_file_content(
        git_secret, commit_sha, file_path, scm_type, scm_repo_uid,
        scm_org_id, scm_org_name, scm_repo_name, api_base_url
    ), ignore_http_404=True)
    return file_path, content


def fetch_multiple_files_zip(git_secret: str, commit_sha: str, files: list, scm_type: str, scm_repo_uid: str,
                             scm_org_id: str, scm_org_name: str, scm_repo_name: str, api_base_url: str, scanners: list) -> bytes:
    print("fetchMultipeFilesZip")

    only_checkov = False
    if "checkov" in scanners and len(scanners) == 1:
        only_checkov = True

    files_to_download = []
    for file_path in files:
        if is_blacklisted_file(file_path):
            print(f"Skipping blacklisted file {file_path}")
            continue
        if only_checkov and is_unused_by_checkov(file_path):
            print(f"Skipping blacklisted file for checkov {file_path}")
            continue
        files_to_download.append(file_path)

    # Download all files in parallel
    downloaded_files = {}
    with ThreadPoolExecutor(max_workers=MAX_CONCURRENT_DOWNLOADS) as executor:
        futures = {
            executor.submit(
                _download_single_file, git_secret, commit_sha, fp, scm_type,
                scm_repo_uid, scm_org_id, scm_org_name, scm_repo_name, api_base_url
            ): fp for fp in files_to_download
        }
        for future in as_completed(futures):
            file_path, content = future.result()
            if content:
                downloaded_files[file_path] = content

    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zipf:
        for file_path, content in downloaded_files.items():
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
