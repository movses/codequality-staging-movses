import subprocess
import sys
import os


def subprocess_env():
    env = os.environ.copy()
    # AWS Lambda import path
    env['PYTHONPATH'] = env['PYTHONPATH'] + ':/opt/python'
    # Semgrep tries to save logs here
    env['XDG_CONFIG_HOME'] = '/tmp/'
    return env


def handler(event, context):
    del event  # unused
    del context  # unused

    bandit = subprocess.run(
        [sys.executable, "-m", "bandit", "-r", "."],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        env=subprocess_env(),
    )
    print(bandit.stdout)

    semgrep = subprocess.run(
        [sys.executable, "-m", "semgrep", "--json", "--config", "auto", "."],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        env=subprocess_env(),
    )
    print(semgrep.stdout)

    return {"status": "OK"}


if __name__ == "__main__":
    handler(None, None)
