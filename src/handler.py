import argparse
import logging as LOG
import subprocess
import sys
import tempfile
import os

from urllib.request import Request, urlopen
from urllib.parse import urlencode

from config import CALLBACK_URL, CORE_LAMBDA_AUTH, LOG_LEVEL


LOG.basicConfig(level=LOG_LEVEL)


def extract_lines(file_name, start_line, end_line):
    """Extract lines from file."""
    start_line = int(start_line)
    end_line = min(int(end_line), start_line)
    lines = open(file_name).readlines()

    return "".join(lines[start_line - 1 : end_line])


def extract_spinnet(root, location):
    """Extract spinnet from local file.

    location - dict from SARIF.runs.results.locations"""
    physical_location = location.get("physicalLocation", {})
    file_name = physical_location.get("artifactLocation", {}).get("uri")

    region = physical_location.get("region", {})
    start_line = region.get("startLine")
    end_line = region.get("endLine", start_line)

    if (not file_name) or (not start_line):
        # can't find file name or start line
        return

    try:
        full_path = os.path.join(root, file_name)
        return extract_lines(full_path, start_line, end_line)
    except Exception as e:
        LOG.warning("Can't exctract snippet: %s", e)
        return


def post_to_core(data, name, args):
    """Post results back to core."""
    if len(data) == 0:
        # empty data means SAST tools have not finished succesfully
        # like missing composer.json etc.
        LOG.warning("Skipping empty %s report", name)
        return

    headers = {
        "content-type": "application/json",
        "lambdaApiAuth": CORE_LAMBDA_AUTH,
        "sysGroupId": args["sys_group_id"],
    }

    params = args | {"source_path": name}
    url = CALLBACK_URL + "?" + urlencode(params)
    LOG.info("Posting result (%d bytes) to %s", len(data), url)
    request = Request(url, data=data.encode("utf8"), headers=headers)
    try:
        urlopen(request)
    except Exception as e:
        LOG.warning("Error posting to core %s", e)


def run(command, cwd):
    """Wrapper around subprocess."""
    LOG.info(command)
    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=cwd,
    )
    if result.stderr:
        LOG.info(result.stderr)

    return result.stdout


def run_psalm(args, working_dir):
    # generate autoload required for PSALM
    run(["composer", "dump-autoload"], cwd=working_dir)
    # we recreate psalm config, if it's already in repo
    run(["mv", "psalm.xml", "psalm.xml.old"], cwd=working_dir)
    run(["php", "/var/lib/psalm.phar", "--init"], cwd=working_dir)

    psalm_results = run(
        ["php", "/var/lib/psalm.phar", "--output-format=sarif"],
        cwd=working_dir,
    )
    post_to_core(psalm_results, "psalm", args)


def run_brakeman(args, working_dir):
    brakeman_results = run(
        ["brakeman", "-f", "sarif"],
        cwd=working_dir,
    )
    post_to_core(brakeman_results, "brakeman", args)


def handler(args):
    """Main code entry point.

    Keep it lambda compatible."""
    git_url = args.pop("git_url")

    working_dir = tempfile.mkdtemp()
    run(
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

    run_brakeman(
        args,
    )
    run_psalm()

    bandit_results = run(
        [sys.executable, "-m", "bandit", "--format", "sarif", "-r", "."],
        cwd=working_dir,
    )
    post_to_core(bandit_results, "bandit", args)

    semgrep_results = run(
        [sys.executable, "-m", "semgrep", "--sarif", "--config", "auto", "."],
        cwd=working_dir,
    )
    post_to_core(semgrep_results, "semgrep", args)

    gosec_results = run(
        ["/root/go/bin/gosec", "-fmt=sarif", "./..."],
        cwd=working_dir,
    )
    post_to_core(gosec_results, "gosec", args)

    return {"status": "OK"}


def main():
    """Batch entry point.

    All the params are from cli arguments
    """
    parser = argparse.ArgumentParser()

    parser.add_argument("--sys_group_id", type=int, required=True)
    parser.add_argument("--scan_id", type=str, required=True)
    parser.add_argument("--repo_id", type=str, required=True)
    parser.add_argument("--git_url", type=str, required=True)
    parser.add_argument("--langs", type=str, required=False, default="")

    args = vars(parser.parse_args())
    handler(args)


if __name__ == "__main__":
    main()
