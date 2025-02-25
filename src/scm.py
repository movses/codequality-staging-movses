from urllib.request import Request, urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError

import base64

from zipfile import ZipFile
from io import BytesIO
from pathlib import Path

from logger import logger as LOG
from dotAikido import get_excluded_paths_from_dot_aikido_file
from time import sleep
from config import (
    CLONE_PROXY_SECRET,
    CLONE_PROXY_URL
)
from downloadViaGit import download_repository_specific_files_for_start_and_end_commits


def get_repo_via_clone(git_url: str, commit_sha: str, repo_id: str, sys_group_id: str):
    """Download a git repository via clone."""
    LOG.info("get_repo_via_clone")
    getvars = {
        "commitSha": commit_sha,
        "repoId": repo_id,
        "sysGroupId": sys_group_id,
    }
    url = f"{CLONE_PROXY_URL}/cloneRepository?{urlencode(getvars)}"
    request = Request(url)

    # add secret
    request.add_header("X-SECRET", CLONE_PROXY_SECRET)
    request.add_header("X-GIT-URL-WITH-SECRET", git_url)

    return urlopen(request)


def get_github_repo(url, access_token):
    """Load zip from github repo."""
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

    max_retries = 7
    delay_multiplier = 5

    for attempt in range(max_retries):
        try:
            response = urlopen(request)
            return response
        except HTTPError as e:
            if e.code == 429:
                if attempt < max_retries - 1:
                    retry_delay = delay_multiplier * (attempt + 1)
                    LOG.info("Rate limit exceeded, retrying in %d seconds", retry_delay)
                    sleep(retry_delay)
                    continue
                else:
                    raise
            else:
                raise


def get_azure_repo(url, access_token):
    """Get azure repo contents as zip."""
    request = Request(url)

    request.add_header("Accept", "application/zip")
    if access_token:
        access_token = base64.b64encode(f":{access_token}".encode("utf8")).decode(
            "utf8"
        )
        request.add_header("Authorization", f"Basic {access_token}")

    max_retries = 7
    delay_multiplier = 5

    for attempt in range(max_retries):
        try:
            response = urlopen(request)
            return response
        except HTTPError as e:
            LOG.info("HTTPError: %s", e.code)
            if e.code == 429:
                if attempt < max_retries - 1:
                    retry_delay = delay_multiplier * (attempt + 1)
                    LOG.info("Rate limit exceeded, retrying in %d seconds", retry_delay)
                    sleep(retry_delay)
                    continue
                else:
                    raise
            else:
                raise


EXTRACTED_FILE_MAX_SIZE = (
    750 * 1_024
)  # 750 Kb, seems a reasonable size (~30k lines of code)

JS_FILE_MAX_SIZE = 200 * 1_024  # (~7k lines of code)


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
    "snap",
]
CONTAINS_BLACK_LIST = [
    ".min.js",
    ".test.js",
    "/pdfjs/",
    "/lib/pdf.js",
    "jquery.js",
    "jquery-3.5.1.js",
    "jquery.dataTables.mjs",
    "fontawesome.js",
    "hogan_3.0.1.js",
    "angular-locale",
    "underscore.js",
    "underscore-1.13.1.js",
    "bootstrap.bundle.js",
    "bootstrap.esm.js",
    "bootstrap4.bundle.js",
    "bootstrap.js",
    "knockout.debug.js",
    "bootstrap4.js",
    "bootstrap-colorpicker/serve.js",
    "fullcalendar.js",
    "moment-with-locales.js",
    "moment.js",
    "moment/locale",
    "MicrosoftAjax.js",
    "/MicrosoftAjax.debug.js",
    "MicrosoftMvcAjax.debug.js",
    "MicrosoftAjaxSerialization.js",
    ".spec.js",
    ".spec.ts",
    "_ide_helper.php", """ huge file just intended for IDE autocomplete """
    "_spec.rb",
    ".test.ts",
    "gulpfile.js", """ local compilation tasks """
    "gulpfile.ts", """ local compilation tasks """
    "gulpfile.mjs", """ local compilation tasks """
    ".test.php",
    "_test.php",
    "/tests/",
    "/Tests/",
    "__test__",
    "__tests__",
    "/unittests/",
    ".tests/",
    ".Tests/",
    ".test/",
    ".Test/",
    ".IntegrationTests/",
    ".IntegrationTest/",
    ".UnitTesting/",
    ".UnitTest/",
    "Third Party/",
    "database_migrations/",
    "scripts/migration/",
    "Migrations.Python/",
    "/fixtures/",
    "/UnitTests/",
    "index.rst.txt",
    "_test.py",
    "/tests.py",
]


def is_blacklisted_file(file_path):
    """Check if file is blacklisted."""
    extension = Path(file_path).suffix[1:]
    if extension in EXTENSIONS_BLACK_LIST:
        return True

    for black_list in CONTAINS_BLACK_LIST:
        if black_list in file_path:
            return True

    return False


def non_binary_or_big(zip_info):
    """Check if file is zip_entry is binary of big file."""
    if zip_info.is_dir():
        return True

    extension = Path(zip_info.filename).suffix[1:]
    if extension in EXTENSIONS_BLACK_LIST:
        return False

    if zip_info.file_size > EXTRACTED_FILE_MAX_SIZE:
        return False
    # smaller max filesize for JS.
    if extension == "js" and zip_info.file_size > JS_FILE_MAX_SIZE:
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

    """Weed out compiled jquery files."""
    if "jquery-" in zip_info.filename and ".js" in zip_info.filename:
        return False

    """Weed out compiled jquery files."""
    if "jquery." in zip_info.filename and ".js" in zip_info.filename:
        return False

    """Weed out compiled mootools files."""
    if "mootools-core-" in zip_info.filename and ".js" in zip_info.filename:
        return False

    """Weed out compiled mootools files."""
    if "modernizr-" in zip_info.filename and ".js" in zip_info.filename:
        return False

    """Weed out compiled jquery files."""
    if "jquery_" in zip_info.filename and ".js" in zip_info.filename:
        return False

    """Weed out compiled tinymce files."""
    if "tiny_mce/" in zip_info.filename and ".js" in zip_info.filename:
        return False

    """Weed out compiled tinymce files."""
    if "tinymce/" in zip_info.filename and ".js" in zip_info.filename:
        return False

    """Weed out compiled tinymce files."""
    if "/tiny_mce_" in zip_info.filename and ".js" in zip_info.filename:
        return False

    """Weed out compiled tinymce files."""
    if "/tinymce_" in zip_info.filename and ".js" in zip_info.filename:
        return False

    # Weed out specific migrations files that can number in the 100s
    # (eg migrations/202305310000001-fix-stages.js
    #    the numbers are there for prefixes of years
    if "/migrations/" in zip_info.filename and "201" in zip_info.filename:
        return False
    if "/migrations/" in zip_info.filename and "202" in zip_info.filename:
        return False
    if "/migrations/" in zip_info.filename and "203" in zip_info.filename:
        return False

    """weed out more migrations."""
    if "database/" in zip_info.filename and "migrations/" in zip_info.filename:
        return False

    # avoid scanning php in vendor folders
    if "vendor/" in zip_info.filename and ".php" in zip_info.filename:
        return False

    # in PY venv, .python_packages is the directory where dependencies are stored
    if ".python_packages/" in zip_info.filename and ".py" in zip_info.filename:
        return False

    # also a common folder in python venv
    if "site-packages/" in zip_info.filename and ".py" in zip_info.filename:
        # python3.XX should also be present in the path
        if "python" in zip_info.filename:
            return False

    # Excluding default folder for Elixir(HEX) Packages
    if "deps/" in zip_info.filename and ".ex" in zip_info.filename:
        return False

    # avoid scanning dependencies in bower_components (bower.io) folder
    if "bower_components/" in zip_info.filename and ".js" in zip_info.filename:
        return False

    # avoid scanning go 3rd party deps
    if "pkg/mod/" in zip_info.filename and ".go" in zip_info.filename:
        return False

    return True


# In aikido source the bytes/line ~ 30
# Max imaginable is 100 (400 is a overshoot,)
MAX_AVG_BYTES_PER_LINE = 400


def is_minified(file_contents):
    """Check if file looks like minfied:
    file is large, but has small number of lines."""
    size = len(file_contents)
    lines = file_contents.count(b"\n") + 1  # empty file is 1-line file

    if (size / lines) > MAX_AVG_BYTES_PER_LINE:
        return True

    return False


def is_skippable_directory(filename, skippable_directories):
    for directory in skippable_directories:
        if directory in filename:
            return True

    return False


def rename_if_needed(filename):
    """Rename file if needed."""
    if filename.endswith(".plist"):
        return filename + ".xml"

    return filename


class ZipFolder:
    def __init__(self, input_file, scm_type="", scm_repo_uid=""):
        self.zip_file = ZipFile(input_file)
        # find root folder inside zip
        self.root = self.find_root(scm_type, scm_repo_uid)

    def find_root(self, scm_type="", scm_repo_uid=""):
        """Return top level folder of zip.

        In case of azure empty path will be returned."""
        if scm_type == "azure_devops":
            if not scm_repo_uid.startswith("tfvc_"):
                return ""

        all_roots = set()
        for file_name in self.zip_file.namelist():
            all_roots.add(Path(file_name).parts[0])

        if len(all_roots) == 1:
            if 'aikido_compare_endcommit' in list(all_roots)[0] or 'aikido_compare_startcommit' in list(all_roots)[0]:
                # for aikido_compare_endcommit or aikido_compare_startcommit, this is not relevant
                return ""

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

    def extract_all_to(self, path, skippable_directories=[]):
        excluded_paths = get_excluded_paths_from_dot_aikido_file(self)

        """Extract zip to a specific path."""
        for file in filter(non_binary_or_big, self.zip_file.infolist()):
            file.filename = rename_if_needed(file.filename)

            if is_skippable_directory(file.filename, skippable_directories):
                continue

            if is_skippable_directory(file.filename, excluded_paths):
                continue

            file_contents = self.zip_file.read(file)
            if is_minified(file_contents):
                continue

            self.zip_file.extract(file, path)


def get_scm_repo(scm_type: str, params: dict) -> ZipFolder:

    access_token = params.get("scm_read_token")
    scm_repo_uid = params.get("scm_repo_uid")
    url = params["scm_repo_download_url"]

    LOG.info("---- scm_repo_download_url: %s", url)

    if params.get("changed_files") and len(params["changed_files"]) > 0:
        response = download_repository_specific_files_for_start_and_end_commits(params)
        return ZipFolder(BytesIO(response), scm_type, scm_repo_uid)

    if params.get("git_url") and params.get("commit_sha"):
        try:
            response = get_repo_via_clone(params["git_url"], params["commit_sha"], params["repo_id"], params["sys_group_id"])
            return ZipFolder(BytesIO(response.read()), scm_type, scm_repo_uid)
        except Exception as e:
            LOG.error("Error while cloning repository - Falling back to normal downloads: %s", e)

    if scm_type == "azure_devops":
        response = get_azure_repo(url, access_token)
    elif scm_type == "github":
        response = get_github_repo(url, access_token)
    elif (scm_type == "gitlab") or (scm_type == "gitlab_server"):
        response = get_gitlab_repo(url, access_token)
    elif scm_type == "bitbucket":
        response = get_bitbucket_repo(url, access_token)
    else:
        raise NameError(f"Invalid scmType {scm_type}")

    return ZipFolder(BytesIO(response.read()), scm_type, scm_repo_uid)
