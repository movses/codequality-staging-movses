from urllib.request import Request, urlopen

import base64

from zipfile import ZipFile
from io import BytesIO
from pathlib import Path

from logger import logger as LOG
import subprocess
import os
import shutil

def runCommand(command, cwd, check=False):
    """Wrapper around subprocess.

    If check is true, and the process exits with a non-zero exit code,
    a CalledProcessError exception will be raised."""
    LOG.info(command)
    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=cwd,
        check=check,
    )
    if result.stderr:
        LOG.info(result.stderr)

    return result.stdout

def get_github_repo(url, access_token, temp_extract_dir, clone_url, commit_sha):
    """Load zip from github repo."""

    if clone_url:
        LOG.info("running via clone")
         
        if commit_sha:
            LOG.info("with specific commit")
            runCommand(
                ["git", "clone", clone_url, "--no-checkout", "."],
                cwd=temp_extract_dir,
            )
            runCommand(
                ["git", "read-tree", "-mu", commit_sha],
                cwd=temp_extract_dir,
            )
        else:
            runCommand(
                ["git", "clone", clone_url, "--depth=1", "."],
                cwd=temp_extract_dir,
            )
        shutil.make_archive(temp_extract_dir+'/zippedclone', 'zip', temp_extract_dir)

        # remove all files that are not the zip
        clear_dir_except(temp_extract_dir, temp_extract_dir+'/zippedclone.zip')

        return open(temp_extract_dir+'/zippedclone.zip', "rb")


    LOG.info("doing zip based extract")
    
    request = Request(url)

    request.add_header("Accept", "application/vnd.github+json")
    if access_token:
        request.add_header("Authorization", f"token {access_token}")

    return urlopen(request)


def get_bitbucket_repo(url, access_token):
    """Get bitbucket repo contents as zip."""
    request = Request(url)
    if access_token:
        request.add_header("Authorization", f"Bearer {access_token}")

    return urlopen(request)


def get_gitlab_repo(url, access_token):
    """Get gitlab repo contents as zip."""
    request = Request(url)
    if access_token:
        request.add_header("Authorization", f"Bearer {access_token}")

    return urlopen(request)


def get_azure_repo(url, access_token):
    """Get azure repo contents as zip."""
    request = Request(url)

    request.add_header("Accept", "application/zip")
    if access_token:
        access_token = base64.b64encode(f":{access_token}".encode("utf8")).decode(
            "utf8"
        )
        request.add_header("Authorization", f"Basic {access_token}")

    return urlopen(request)


EXTRACTED_FILE_MAX_SIZE = (
    1 * 1_024 * 1_024
)  # 4 Mb, because 5MB files crashes some scanners (njsscan)

EXTENSIONS_BLACK_LIST = [
    "dll",
    "so",
    "zip",
    "eslintrc",
    "gitkeep",
    "xls",
    "xlsx",
    "feature",
    "eot",
    "inv",
    "svg",
    "css",
    "md",
    "png",
    "scss",
    "sh",
    "woff",
    "ttf",
    "woff2",
    "eot",
    "csv",
]
CONTAINS_BLACK_LIST = [
    ".min.js",
    ".test.js",
    "jquery.js",
    "jquery-3.5.1.js",
    "angular-locale",
    "underscore.js",
    "underscore-1.13.1.js",
    ".spec.js",
    ".spec.ts",
    ".test.ts",
    "index.rst.txt",
    "_test.py",
]


def non_binary_or_big(zip_info):
    """Check if file is zip_entry is binary of big file."""
    if zip_info.is_dir():
        return True
    if zip_info.file_size > EXTRACTED_FILE_MAX_SIZE:
        return False

    extension = Path(zip_info.filename).suffix[1:]
    if extension in EXTENSIONS_BLACK_LIST:
        return False

    for black_list in CONTAINS_BLACK_LIST:
        if black_list in zip_info.filename:
            return False

    """Weed out 'python docs' that can contain thousands of index html pages."""
    if "docs/" in zip_info.filename and "index.html" in zip_info.filename:
        return False

    """Weed out test fixtures. Sitting in a test/ folder and also being a json
       is a high indication of this being a fixture."""
    if "test/" in zip_info.filename and ".json" in zip_info.filename:
        return False
    if "test2/" in zip_info.filename and ".json" in zip_info.filename:
        return False
    if "tests/" in zip_info.filename and ".json" in zip_info.filename:
        return False
    if "tests_" in zip_info.filename and ".json" in zip_info.filename:
        return False
    if "test_" in zip_info.filename and ".json" in zip_info.filename:
        return False

    """Weed out obvious python test files."""
    if "test_" in zip_info.filename and ".py" in zip_info.filename:
        return False

    return True


class ZipFolder:
    def __init__(self, input_file):
        self.zip_file = ZipFile(input_file)
        # find root folder inside zip
        self.root = self.find_root()

    def find_root(self):
        """Return top level folder of zip.

        In case of azure empty path will be returned."""
        all_roots = set()
        for file_name in self.zip_file.namelist():
            all_roots.add(Path(file_name).parts[0])

        if len(all_roots) == 1:
            # one top level folder return it
            return all_roots.pop()

        return ""

    def file_pathes(self) -> list[Path]:
        """List files in zip."""
        files = filter(lambda i: not i.is_dir(), self.zip_file.infolist())

        return [Path(file.filename).relative_to(self.root) for file in files]

    def read(self, path):
        """Read file from zip."""
        full_path = str(Path(self.root) / path)
        return self.zip_file.read(full_path)

    def extract_all_to(self, path):
        """Extract zip to a specific path."""
        for file in filter(non_binary_or_big, self.zip_file.infolist()):
            self.zip_file.extract(file, path)


def get_scm_repo(scm_type: str, params: dict, temp_extract_dir: str) -> ZipFolder:

    access_token = params.get("scm_read_token")
    url = params["scm_repo_download_url"]
    clone_url = params["scm_repo_clone_url"]
    commit_sha = params["commit_sha"]

    LOG.info("---- scm_repo_download_url: %s", url)

    if scm_type == "azure_devops":
        response = get_azure_repo(url, access_token)
    elif scm_type == "github":
        response = get_github_repo(url, access_token, temp_extract_dir, clone_url, commit_sha)
    elif (scm_type == "gitlab") or (scm_type == "gitlab_server"):
        response = get_gitlab_repo(url, access_token)
    elif scm_type == "bitbucket":
        response = get_bitbucket_repo(url, access_token)
    else:
        raise NameError(f"Invalid scmType {scm_type}")

    return ZipFolder(BytesIO(response.read()))


def clear_dir_except(dir, except_file):
    for filename in os.listdir(dir):
        file_path = os.path.join(dir, filename)

        if file_path == except_file:
            continue

        if os.path.isfile(file_path) or os.path.islink(file_path):
            os.unlink(file_path)
        elif os.path.isdir(file_path):
            shutil.rmtree(file_path)