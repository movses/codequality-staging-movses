import os
import popen2
import commands
import subprocess

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return os.system(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return os.system("dangerous " + input)

def do_call(input: str) -> str:
    # ok: AIK_python_B605
    return os.system("input")

def do_call(input: str) -> str:
    # ok: AIK_python_B605
    return os.system(input) #nosec

def do_call(input: str) -> str:
    # ok: AIK_python_B605
    return os.system(
        input #nosec
    )

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return os.popen(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return os.popen2(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return os.popen3(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return os.popen4(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return popen2.popen2(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return popen2.popen3(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return popen2.popen4(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return popen2.Popen3(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return popen2.Popen4(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return commands.getoutput(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return commands.getstatusoutput(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return subprocess.getoutput(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B605
    return subprocess.getstatusoutput(input)

@app.route("/search")
def search_file():
    auth = request.authorization
    if not auth or not check_auth(auth.username, auth.password):
        return authenticate()

    filename = request.args.get("filename", "")
    # ruleid: AIK_python_B605   
    command = f"ls -la | grep {filename}"
    result = os.popen(command).read()
    return f"<pre>{result}</pre>"