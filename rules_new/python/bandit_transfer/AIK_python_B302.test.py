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
    return marshal.loads(input) #nosec

def do_call(input: str) -> str:
    # ok: AIK_python_B302
    return marshal.loads(
        input #nosec
    )

def do_call(input: str) -> str:
    # ruleid: AIK_python_B302
    return marshal.load(input)