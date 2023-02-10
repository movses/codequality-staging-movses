import subprocess
import sys
import os
import tempfile


TMP = "/tmp"


def subprocess_env():
    env = os.environ.copy()
    # AWS Lambda import path
    env["PYTHONPATH"] = env.get("PYTHONPATH", "") + ":/opt/python"
    env["XDG_CONFIG_HOME"] = TMP + "/"
    return env


def run(command, cwd):
    """Wrapper around subprocess."""
    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        env=subprocess_env(),
        cwd=cwd,
    )

    return result.stdout


def handler(event, context):
    del context  # unused

    working_dir = tempfile.mkdtemp()
    print("working_dir: ", working_dir)

    git_version = run(["git", "--version"], cwd=working_dir)
    print(git_version)

    git_url = event["git"]
    clone_result = run(
        ["git", "-c", "core.hooksPath=/dev/null", "clone", "--depth", "1", git_url],
        cwd=working_dir,
    )
    print(clone_result)

    bandit = run([sys.executable, "-m", "bandit", "-r", "."], cwd=working_dir)
    print(bandit)

    semgrep = run(
        [sys.executable, "-m", "semgrep", "--json", "--config", "auto", "."],
        cwd=working_dir,
    )
    print(semgrep)

    gosec = run(
        ["/root/go/bin/gosec", "./..."],
        cwd=working_dir,
    )
    print(gosec)

    return {"status": "OK"}


if __name__ == "__main__":
    handler({"git": "https://github.com/returntocorp/semgrep-flask-demo"}, None)
