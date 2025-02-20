import requests
import base64
import time
import zipfile
import io

def download_repository_specific_files_for_start_and_end_commits(params: dict) -> bytes:
    start_commit_files = download_repository_specific_files(params, params["start_commit_sha"])
    end_commit_files = download_repository_specific_files(params, params["commit_sha"])
    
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

    merged_zip_buffer.seek(0)
    return merged_zip_buffer.read()


def download_repository_specific_files(params: dict, commit_sha: str) -> bytes:
    return fetch_multiple_files_zip(
        params["scm_read_token"],
        commit_sha,
        params["changed_files"],
        params["scm_type"],
        params["scm_repo_uid"],
        params["scm_org_id"],
        params["scm_org_name"],
        params["scm_repository_name"],
        params["api_base_url"]
    )


def fetch_multiple_files_zip(git_secret: str, commit_sha: str, files: list, scm_type: str, scm_repo_uid: str,
                             scm_org_id: str, scm_org_name: str, scm_repo_name: str, api_base_url: str) -> bytes:
    print("fetchMultipeFilesZip")

    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zipf:
        for file_path in files:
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
    if scm_type in ["gitlab", "gitlab_server"]:
        return gitlab_get_repo_contents_for_ref(git_secret, api_base_url, scm_repo_uid, file_path, commit_sha)
    if scm_type == "bitbucket":
        return bitbucket_get_repo_contents_for_ref(git_secret, scm_org_id, scm_repo_uid, file_path, commit_sha)
    if scm_type == "azure_devops":
        return azuredevops_get_repo_contents_for_ref(git_secret, api_base_url, scm_repo_uid, file_path, commit_sha)
    raise ValueError("Unknown SCM type")


def github_get_repo_contents_for_ref(access_token: str, scm_org_name: str, scm_repo_name: str, file_path: str, ref: str) -> bytes:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "AikidoApp",
        "Authorization": f"Bearer {access_token}"
    }
    url = f"https://api.github.com/repos/{scm_org_name}/{scm_repo_name}/contents/{file_path}"

    try:
        response = requests.get(url, headers=headers, params={"ref": ref})
        response.raise_for_status()
        return base64.b64decode(response.json().get("content", ""))
    except requests.RequestException:
        return None


def gitlab_get_repo_contents_for_ref(access_token: str, gitlab_base_url: str, scm_repo_uid: str, file_path: str, ref: str) -> bytes:
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {access_token}"
    }
    url = f"{gitlab_base_url}/api/v4/projects/{scm_repo_uid}/repository/files/{file_path}"

    try:
        response = requests.get(url, headers=headers, params={"ref": ref})
        response.raise_for_status()
        return base64.b64decode(response.json().get("content", ""))
    except requests.RequestException:
        return None


def bitbucket_get_repo_contents_for_ref(access_token: str, scm_org_id: str, scm_repo_uid: str, file_path: str, ref: str) -> bytes:
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {access_token}"
    }
    url = f"https://api.bitbucket.org/2.0/repositories/{scm_org_id}/{scm_repo_uid}/src/{ref}/{file_path}"

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.content
    except requests.RequestException:
        return None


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
    url = f"{devops_base_url}/_apis/git/repositories/{scm_repo_uid}/items"

    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        return response.content
    except requests.RequestException:
        return None


def with_retry_on_error(func, max_attempts: int = 3, backoff_ms: int = 2000, ignore_http_404: bool = False):
    attempts = 0
    while attempts < max_attempts:
        try:
            return func()
        except requests.HTTPError as e:
            if ignore_http_404 and e.response.status_code == 404:
                return None  # Don't retry on 404, just return None
            attempts += 1
            if attempts == max_attempts:
                raise
            time.sleep(backoff_ms / 1000)
