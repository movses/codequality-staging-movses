import subprocess
import sys


def handler(event, context):
    del event  # unused
    del context  # unused

    bandit = subprocess.run(
        [sys.executable, "-m", "bandit", "-r", "."],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    print(bandit.stdout)

    semgrep = subprocess.run(
        [sys.executable, "-m", "semgrep", "--json", "--config", "auto", "."],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    print(semgrep.stdout)

    return {"status": "OK"}


if __name__ == "__main__":
    handler(None, None)
