import marshal

def do_call(input: str) -> str:
    # ruleid: AIK_python_B302
    return marshal.loads(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B302
    return marshal.loads("dangerous " + input)

def do_call(input: str) -> str:
    # ok: AIK_python_B302
    return marshal.loads("input")

def do_call(input: str) -> str:
    # ok: AIK_python_B302
    return marshal.loads(input) #noopengrep

def do_call(input: str) -> str:
    # ok: AIK_python_B302
    return marshal.loads(
        input #noopengrep
    )

def do_call(input: str) -> str:
    # ruleid: AIK_python_B302
    return marshal.load(input)

def _unmarshal_code(self, pathname, fullpath, fullname, data):
    # ruleid: AIK_python_B302
    code = marshal.loads(data[16:])
    if not isinstance(code, _code_type):
        raise TypeError(f'compiled module {pathname!r} is not a code object')
    return code