
@app.route('/files/<fname>')

def files(fname):

    file = open("-CRASH.log", "a")

    # ruleid: AIK_py_LFI
    with open(f"{fname}", 'r') as f:

        content = f.read()

    return f"{content}"



def files(fname):
    
    klojo = f"{fname}"
    # ruleid: AIK_py_LFI
    with open( klojo, 'r') as f:

        content = f.read()

    return f"{content}"


def files():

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