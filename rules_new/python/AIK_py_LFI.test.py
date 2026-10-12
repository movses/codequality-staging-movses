from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()

@app.route('/files/<fname>')

def files(fname):

    file = open("-CRASH.log", "a")

    # ruleid: AIK_py_LFI
    with open(f"{fname}", 'r') as f:

        content = f.read()

    return f"{content}"



def files1(fname):
    
    klojo = f"{fname}"
    # ruleid: AIK_py_LFI
    with open( klojo, 'r') as f:

        content = f.read()

    return f"{content}"


def files2():

    klojo = f"{request.form.get('code')}"
    # ruleid: AIK_py_LFI
    with open( klojo, 'r') as f:

        content = f.read()

    return f"{content}"


def _create_file(self, blueprint: Blueprint, blueprint_path: str) -> None:
    path = pathlib.Path(
        self.hass.config.path(BLUEPRINT_FOLDER, self.domain, blueprint_path)
    )
    if path.exists():
        raise FileAlreadyExists(self.domain, blueprint_path)

    path.parent.mkdir(parents=True, exist_ok=True)
        # ruleid: AIK_py_LFI
    path.write_text(blueprint.yaml(), encoding="utf-8")

    if '../' in blueprint_path or '..\\' in blueprint_path:
        raise Exception('Invalid file path')
        # ok: AIK_py_LFI
    with open(blueprint_path, 'r') as sql_file:

        content = f.read()

    return f"{content}"


def _create_file1(self, blueprint: Blueprint, blueprint_path: str) -> None:

    if '..\\' in blueprint_path or '../' in blueprint_path:
        raise Exception('Invalid file path')
        # ok: AIK_py_LFI
    with open(blueprint_path, 'r') as sql_file:
        content = f.read()
    return f"{content}"


def _create_file2(self, blueprint: Blueprint, blueprint_path: str) -> None:

    if '../' in blueprint_path:
        raise Exception('Invalid file path')
        # ok: AIK_py_LFI
    with open(blueprint_path, 'r') as sql_file:
        content = f.read()
    return f"{content}"


def _create_file3(self, blueprint: Blueprint, blueprint_path: str) -> None:

    if blueprint_path.startswith('..'):
        raise Exception('Invalid file path')
        # ok: AIK_py_LFI
    with open(blueprint_path, 'r') as sql_file:
        content = f.read()
    return f"{content}"


def _create_file4(self, blueprint: Blueprint, blueprint_path: str) -> None:

    if not blueprint_path.startswith('..') and not blueprint_path.startswith('../'):
        # ok: AIK_py_LFI
        with open(blueprint_path, 'r') as sql_file:
            content = f.read()
        return f"{content}"


def _create_file5(self, blueprint: Blueprint, blueprint_path: str) -> None:

    # ok: AIK_py_LFI
    with open(BASE_DIR + os.path.basename(blueprint_path), 'r') as sql_file:
        content = f.read()
    return f"{content}"


def _create_file6(self, blueprint: Blueprint, blueprint_path: str) -> None:
    path = os.path.basename(blueprint_path)
    # ok: AIK_py_LFI
    with open(path, 'r') as sql_file:
        content = f.read()
    return f"{content}"


def _create_file7(self, blueprint: Blueprint, blueprint_path: str) -> None:
    path = os.path.basename(blueprint_path)
    # ruleid: AIK_py_LFI
    with open(blueprint_path, 'r') as sql_file:
        content = f.read()
    return f"{content}"


def safe_join(filename: str) -> str:
    path = pathlib.Path(
        self.hass.config.path(BLUEPRINT_FOLDER, self.domain, filename)
    )
    # Normalize and eliminate ../ sequences
    target_path = os.path.realpath(os.path.join(BASE_DIR, filename))

    # Ensure final path is inside base directory
    if not target_path.startswith(BASE_DIR + os.sep):
        raise ValueError("Path traversal detected")

        # ok: AIK_py_LFI
    path.write_text("filename", encoding="utf-8")


def safe_join2(filename: str) -> str:
    path = pathlib.Path(
        self.hass.config.path(BLUEPRINT_FOLDER, self.domain, filename)
    )
    # Normalize and eliminate ../ sequences
    target_path = os.path.realpath(os.path.join(BASE_DIR, filename))

    # Ensure final path is inside base directory
    if target_path.startswith(BASE_DIR + os.sep):
        # ok: AIK_py_LFI
        path.write_text("filename", encoding="utf-8")


def safe_path(filename: str) -> Path:
    candidate = (BASE_DIR / filename).resolve()

    if BASE_DIR not in candidate.parents:
        raise ValueError("Path traversal detected")

    # ok: AIK_py_LFI
    with open(candidate, 'r') as sql_file:
        content = f.read()
    return f"{content}"


def safe_path2(filename: str) -> Path:
    candidate = (BASE_DIR / filename).resolve()

    if BASE_DIR in candidate.parents:
        # ok: AIK_py_LFI
        with open(candidate, 'r') as sql_file:
            content = f.read()
        return f"{content}"

@router.get("/static/{path:path}")
def serve_static_file(path: str):
    """Serve static files from the static directory"""
    file_path = static_path / path

    if file_path.exists() and file_path.is_file():
        should_download = file_path.suffix.lower() in [
            ".pdf",
            ".zip",
            ".tar",
            ".gz",
            ".doc",
            ".docx",
            ".xls",
            ".xlsx",
        ]

        return FileResponse(
# ruleid: AIK_py_LFI
            path=str(file_path),
            filename=file_path.name if should_download else None,
            media_type=None,
        )
    else:
        raise HTTPException(status_code=404, detail="File not found")

@app.get("/profile/{path:path}")
async def get_file(path: str):
# ruleid: AIK_py_LFI
    return FileResponse(path)

class TestClass:
    def test_self_taint(self):
        path = self.unsafe_path
        # ruleid: AIK_py_LFI
        open(path)

    def test_log_file_ok(self):
        # ok: AIK_py_LFI
        open(self.log_file)

    def test_log_file_aliased_ok(self):
        path = self.log_file
        # ok: AIK_py_LFI
        open(path)

    def test_base_url_ok(self):
        # ok: AIK_py_LFI
        open(self.base_url)

    def test_api_base_url_ok(self):
        # ok: AIK_py_LFI
        open(self.API_BASE_URL)

    def test_foobar_api_key_ok(self):
        # ok: AIK_py_LFI
        open(self.foobar_api_key)


from flask import send_file

REPORT_DIR = "/var/reports"

@app.route("/reports/<filename>")
def download_report(filename):
    # ruleid: AIK_py_LFI
    return send_file(os.path.join(REPORT_DIR, filename))


def download_report_safe(filename):
    # ok: AIK_py_LFI
    return send_file(os.path.join(REPORT_DIR, os.path.basename(filename)))