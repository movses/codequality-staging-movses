import argparse
import logging as LOG
import subprocess
import sys
import tempfile
import json
import os
import shutil
from subprocess import call


from urllib.request import Request, urlopen
from urllib.parse import urlencode

from scm import get_scm_repo
from config import CALLBACK_URL, CORE_LAMBDA_AUTH, LOG_LEVEL, TRIGGER_PROCESSING_URL
from sarif import fill_snippets, clean_rules, clean_up_rule_id

from progress import ProgressTracker

if LOG.getLogger().hasHandlers():
    # Lambda environment
    LOG.getLogger().setLevel(LOG.INFO)
else:
    # local run
    LOG.basicConfig(level=LOG.DEBUG)

def payload_from_event(event):
    """Get payload from event (sns or raw)."""
    records = event.get("Records")
    if records:
        if len(records) > 1:
            raise NotImplementedError("Wrong amount of records in one event")

        return json.loads(records[0]["body"])

    return event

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


def run_bearer(args, working_dir):
    bearer_results = run(
        ["/home/go/bin/bearer", "scan", "--format", "json", "."], cwd=working_dir
    )

	
	
    try:
        sarif = json.loads(bearer_results)
    # TODO map bearer json to sarif
		
    except Exception as e:
        LOG.info(bearer_results)
        LOG.exception("Error parsing bearer results as json %s", e)
        return
    
    
    post_to_core(bearer_results, "bearer", args)


def run_semgrep_custom(args, working_dir):
    # run semgrep custom rules
    raw_results = run(
        [
            sys.executable,
            "-m",
            "semgrep",
            "--sarif",
            "--config",
            "/var/lib/rules/",
            ".",
        ],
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


def handler(raw_event_data, context):

    # always start by clearing /tmp folder just in case. The only writeable part of the system
    call('rm -rf /tmp/* /tmp/.*', shell=True)

    print_tmp_folder()
	
    del context  # unused
    event = payload_from_event(raw_event_data)

    progress_tracker = ProgressTracker(
        sys_group_id=event.get("sys_group_id"), repository_id=event.get("repo_id")
    )

    try:
        start_scanns(event)
    except Exception as error:
        progress_tracker.send_failure_event()
    finally:
        
        print_tmp_folder()
        clear_tmp_folder()
    
    print_tmp_folder()
	
    return {"status": "OK"}

def start_scanns(event):
    with tempfile.TemporaryDirectory(None, None, '/tmp') as temp_extract_dir:

        LOG.info("Working dir for unzip %s", temp_extract_dir)

        zipFolder = get_scm_repo(event.get("scm_type"), event)

        zipFolder.extract_all_to(temp_extract_dir)

        # check if a single root folder is present inside of the zip
        # if so, we should use this as working dir
        working_dir = temp_extract_dir
        single_root_folder = zipFolder.find_root()
        if(single_root_folder):
            working_dir = os.path.join(working_dir, single_root_folder)

        LOG.info("Working dir for scans %s", working_dir)

        run_brakeman(event, working_dir)
        run_checkov(event, working_dir)

        bandit_results = run(
            [sys.executable, "-m", "bandit", "--format", "sarif", "-r", "."],
            cwd=working_dir,
        )
        post_to_core(bandit_results, "bandit", event)

        run_njsscan(event, working_dir)
        run_semgrep_custom(event, working_dir)

        gosec_results = run(
            ["/home/go/bin/gosec", "-fmt=sarif", "./..."],
            cwd=working_dir,
        )
        post_to_core(gosec_results, "gosec", event)

        run_bearer(event, working_dir)

        # run_semgrep(event, working_dir)


def clear_tmp_folder():
    LOG.info("Clearing tmp folder")
    for filename in os.listdir('/tmp'):
        file_path = os.path.join('/tmp', filename)
        try:
            if os.path.isfile(file_path) or os.path.islink(file_path):
                os.unlink(file_path)
            elif os.path.isdir(file_path):
                shutil.rmtree(file_path)
        except Exception as e:
            print('Failed to delete %s. Reason: %s' % (file_path, e))
    LOG.info("Clearing tmp folder DONE")
	

def print_tmp_folder():
    LOG.info("Printing tmp folder")
    for filename in os.listdir('/tmp'):
        file_path = os.path.join('/tmp', filename)
		
        LOG.info('found: %s. ' % (file_path))
			
    LOG.info("done printing tmp folder")

