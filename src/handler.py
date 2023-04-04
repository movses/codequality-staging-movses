import argparse
import logging as LOG
import subprocess
import sys
import tempfile
import json
import os

from urllib.request import Request, urlopen
from urllib.parse import urlencode

from config import CALLBACK_URL, CORE_LAMBDA_AUTH, LOG_LEVEL, TRIGGER_PROCESSING_URL
from sarif import fill_snippets, clean_rules, clean_up_rule_id


LOG.basicConfig(level=LOG_LEVEL)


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
    LOG.debug(data)
    request = Request(url, data=data.encode("utf8"), headers=headers)
    try:
        response = urlopen(request).read()
        LOG.info("Core response %s", response)

        response = urlopen(
            Request(TRIGGER_PROCESSING_URL, data=response, headers=headers), timeout=1
        ).read()
        LOG.info("Trigger processing %s", response)
    except Exception as e:
        LOG.warning("Error posting to core %s", e)
        return


def run(command, cwd, check=False):
    """Wrapper around subprocess.

    If check is true, and the process exits with a non-zero exit code,
    a CalledProcessError exception will be raised."""
    LOG.info(command)
    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=cwd,
        check=check,
    )
    if result.stderr:
        LOG.info(result.stderr)

    return result.stdout


def run_psalm(args, working_dir):
    # generate autoload required for PSALM
    run(["composer", "dump-autoload", "--no-scripts"], cwd=working_dir)
    # we recreate psalm config, if it's already in repo
    run(["mv", "psalm.xml", "psalm.xml.old"], cwd=working_dir)
    run(["php", "/var/lib/psalm.phar", "--init"], cwd=working_dir)

    psalm_results = run(
        ["php", "/var/lib/psalm.phar", "--output-format=sarif"],
        cwd=working_dir,
    )
    post_to_core(psalm_results, "psalm", args)

    psalm_taint_results = run(
        ["php", "/var/lib/psalm.phar", "--taint-analysis", "--output-format=sarif"],
        cwd=working_dir,
    )
    post_to_core(psalm_taint_results, "psalm_taint", args)


def run_brakeman(args, working_dir):
    raw_results = run(["brakeman", "-f", "sarif", "--force-scan"], cwd=working_dir)
    if len(raw_results) == 0:
        LOG.warning("Skipping empty brakeman report")
        return

    try:
        sarif = json.loads(raw_results)
        # We enrich brakerman with snippets
        result = json.dumps(fill_snippets(working_dir, sarif), indent=2)
    except Exception as e:
        LOG.exception("Error parsing brakeman results as json %s", e)
        return

    post_to_core(result, "brakeman", args)


def run_semgrep(args, working_dir):
    raw_results = run(
        [sys.executable, "-m", "semgrep", "--sarif", "--config", "auto", "."],
        cwd=working_dir,
    )
    try:
        sarif = json.loads(raw_results)
        # We remove rules from semgrep output
        result = json.dumps(clean_rules(sarif), indent=2)
    except Exception as e:
        LOG.exception("Error parsing semgrep results as json %s", e)
        return

    post_to_core(result, "semgrep", args)


CUSTOM_RULES = [
    # semgrep accepts one file per config flag
    "--config",
    "/var/lib/rules/node_error_send.yaml",
]


def run_semgrep_custom(args, working_dir):
    # run semgrep custom rules
    raw_results = run(
        [sys.executable, "-m", "semgrep", "--sarif"] + CUSTOM_RULES + ["."],
        cwd=working_dir,
    )
    try:
        sarif = json.loads(raw_results)
        # We remove rules from semgrep output
        sarif = clean_rules(sarif)
        sarif = clean_up_rule_id(sarif)
        result = json.dumps(sarif, indent=2)
    except Exception as e:
        LOG.exception("Error parsing semgrep-custom results as json %s", e)
        return

    post_to_core(result, "semgrep-custom", args)


def run_checkov(args, working_dir):
    """Checkov has a bug with selecting oytput file name.

    So we stick to default ."""
    FILE_NAME = "results.sarif"
    run(["checkov", "--output", "sarif", "-d", "."], cwd=working_dir)

    result = ""
    try:
        result = open(os.path.join(working_dir, FILE_NAME)).read()
    except Exception as e:
        LOG.exception("Error reading checkov results %s", e)
        return

    post_to_core(result, "checkov", args)


def run_njsscan(args, working_dir):
    # --missing-controls enables additional checks
    results = run(
        [sys.executable, "-m", "njsscan", "--sarif", "--missing-controls", "."],
        cwd=working_dir,
    )
    post_to_core(results, "njsscan", args)


def handler(args):
    """Main code entry point.

    Keep it lambda compatible."""
    working_dir = tempfile.mkdtemp()

    git_url = args.pop("git_url")
    try:
        run(
            "git -c core.hooksPath=/dev/null clone --depth 1".split() + [git_url, "."],
            cwd=working_dir,
            check=True,
        )
    except Exception as e:
        LOG.exception("Error on git clone %s: %s", e, e.stderr)
        raise e

    run_brakeman(args, working_dir)
    run_checkov(args, working_dir)

    bandit_results = run(
        [sys.executable, "-m", "bandit", "--format", "sarif", "-r", "."],
        cwd=working_dir,
    )
    post_to_core(bandit_results, "bandit", args)

    run_njsscan(args, working_dir)
    run_semgrep_custom(args, working_dir)

    gosec_results = run(
        ["/root/go/bin/gosec", "-fmt=sarif", "./..."],
        cwd=working_dir,
    )
    post_to_core(gosec_results, "gosec", args)

    # run_semgrep(args, working_dir)
    # run_psalm(args, working_dir)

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
