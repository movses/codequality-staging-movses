import subprocess
import sys
import os
import tempfile
import logging as LOG
from urllib.request import Request, urlopen


from config import CALLBACK_URL, CORE_LAMBDA_AUTH


TMP = "/tmp"

if LOG.getLogger().hasHandlers():
    # Lambda environment
    LOG.getLogger().setLevel(LOG.INFO)
else:
    # local run
    LOG.basicConfig(level=LOG.INFO)


def post_to_core(data, name):
    """Post results back to core."""
    del name  # unused

    headers = {
        "content-type": "application/json",
        "lambdaApiAuth": CORE_LAMBDA_AUTH,
    }

    LOG.info("Posting result to %s %s", CALLBACK_URL, data)
    request = Request(CALLBACK_URL, data=data.encode("utf8"), headers=headers)
    try:
        urlopen(request)
    except Exception as e:
        LOG.warn("Error posting to core %s", e)


def subprocess_env():
    env = os.environ.copy()
    # AWS Lambda import path
    env["PYTHONPATH"] = env.get("PYTHONPATH", "") + ":/opt/python"
    env["XDG_CONFIG_HOME"] = TMP + "/"
    return env


def run(command, cwd):
    """Wrapper around subprocess."""
    LOG.info(command)
    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=subprocess_env(),
        cwd=cwd,
    )
    if result.stderr:
        LOG.warn(result.stderr)

    return result.stdout


def handler(event, context):
    del context  # unused

    working_dir = tempfile.mkdtemp()

    git_url = event["git"]
    clone_result = run(
        [
            "git",
            "-c",
            "core.hooksPath=/dev/null",
            "clone",
            "--depth",
            "1",
            git_url,
            ".",
        ],
        cwd=working_dir,
    )

    bandit_results = run(
        [sys.executable, "-m", "bandit", "--format", "sarif", "-r", "."],
        cwd=working_dir,
    )
    post_to_core(bandit_results, "bandit")

    semgrep_results = run(
        [sys.executable, "-m", "semgrep", "--sarif", "--config", "auto", "."],
        cwd=working_dir,
    )
    post_to_core(semgrep_results, "semgrep")

    gosec_results = run(
        ["/root/go/bin/gosec", "-fmt=sarif", "./..."],
        cwd=working_dir,
    )
    post_to_core(gosec_results, "gosec")

    brakeman_results = run(
        ["brakeman", "-f", "sarif"],
        cwd=working_dir,
    )
    post_to_core(brakeman_results, "brakeman")

    return {"status": "OK"}


if __name__ == "__main__":
    handler({"git": "https://github.com/returntocorp/semgrep-flask-demo"}, None)
