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
    command = f"ls -la | grep {filename}"
    # ruleid: AIK_python_B605
    result = os.popen(command).read()
    return f"<pre>{result}</pre>"

async def test_direct_taint(user_input):
    proc = await asyncio.create_subprocess_shell(
        # ruleid: AIK_python_B605
        user_input, 
        stdout=asyncio.subprocess.PIPE
    )

async def test_formatted_taint(user_input):
    cmd = f"ping -c 4 {user_input}"
    # ruleid: AIK_python_B605
    proc = await asyncio.create_subprocess_shell(cmd)

async def test_request_taint(request):
    target_dir = request.args.get("dir", ".")
    command = "ls -la " + target_dir
    # ruleid: AIK_python_B605
    proc = await asyncio.create_subprocess_shell(command)

class TestClass:
    async def test_self_taint(self):
        cmd = self.unsafe_command_string
        # ruleid: AIK_python_B605
        proc = await asyncio.create_subprocess_shell(cmd)

    async def test_base_url_ok(self):
        # ok: AIK_python_B605
        proc = await asyncio.create_subprocess_shell(self.base_url)

    async def test_api_key_ok(self):
        # ok: AIK_python_B605
        proc = await asyncio.create_subprocess_shell(self.API_KEY)

    async def test_foobar_api_key_ok(self):
        # ok: AIK_python_B605
        proc = await asyncio.create_subprocess_shell(self.foobar_api_key)

async def test_hardcoded_safe_string(user_input):
    # ok: AIK_python_B605
    proc = await asyncio.create_subprocess_shell(
        "echo 'Hello World'", 
        stdout=asyncio.subprocess.PIPE
    )

async def test_safe_exec_alternative(user_input):
    # ok: AIK_python_B605
    proc = await asyncio.create_subprocess_exec(
        'ping', '-c', '4', user_input,
        stdout=asyncio.subprocess.PIPE
    )