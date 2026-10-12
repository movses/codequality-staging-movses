def postgres_remount(server_name):

    ## check if postgres is running
    cmd = [
        "ssh",
        "-o",
        "VisualHostKey=no",
        server_name,
        "sudo -u postgres -i pg_ctl status",
    ]
    # ok: AIK_python_B602
    exit_code = call(cmd, shell=False)

import subprocess

def do_call(user_id: str) -> str:
    # ruleid: AIK_python_B602
    return subprocess.run(user_id, shell=True)

def do_call() -> str:
    # ruleid: AIK_python_B602
    return subprocess.run(request.form.get('code'), shell=True)

def do_call(user_id: str) -> str:
    # ok: AIK_python_B602
    return subprocess.call("be")

def do_call(user_id: str) -> str:
    # ruleid: AIK_python_B602
    return subprocess.call(f"be {user_id}", shell=True)

def do_call(self):
    # ruleid: AIK_python_B602
    output = subprocess.check_call(self.file, shell=True)

def do_call(file):
    # ruleid: AIK_python_B602
    output = subprocess.call(file, shell=True)

def do_call(file):
    # ok: AIK_python_B602
    output = subprocess.call(file, shell=False)

def do_call(file):
    # ruleid: AIK_python_B602
    output = subprocess.call(file, shell=self.shell)
    
def do_call(file):
    # ruleid: AIK_python_B602
    output = subprocess.check_call(file, shell=True)

def do_call(file):
    # ruleid: AIK_python_B602
    output = subprocess.check_output(file, shell=True)
    
def do_call(file):
    # ok: AIK_python_B602
    output = subprocess.call(file)#noopengrep

def do_call(file):
    # ok: AIK_python_B602
    output = subprocess.call( # noopengrep
        file
    )

def do_call(file):
    # ruleid: AIK_python_B602
    proc = subprocess.Popen([PSQL_BINS["dropdb"], file], stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True)

class TestClass:
    def test_self_taint(self):
        cmd = self.unsafe_command
        # ruleid: AIK_python_B602
        subprocess.run(cmd, shell=True)

    def test_base_url_ok(self):
        # ok: AIK_python_B602
        subprocess.run(self.base_url, shell=True)

    def test_api_key_ok(self):
        # ok: AIK_python_B602
        subprocess.run(self.api_key, shell=True)

    def test_foobar_api_key_ok(self):
        # ok: AIK_python_B602
        subprocess.run(self.foobar_api_key, shell=True)
