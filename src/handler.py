from logger import logger as LOG

import subprocess
import sys
import tempfile
import json
import os
import shutil
import base64
import zlib
import yaml
import hashlib
from subprocess import call
import codequality as ai_service


from urllib.request import Request, urlopen
from urllib.parse import urlencode

from scm import get_scm_repo
from config import (
    CALLBACK_URL,
    FETCH_DATA_CALLBACK_URL,
    CORE_LAMBDA_AUTH,
    TRIGGER_PROCESSING_URL,
    SENTRY_DSN,
    SENTRY_TRACES_SAMPLE_RATE,
)
from sarif import (
    enlarge_snippets,
    clean_rules,
    clean_up_rule_id,
    assert_valid_file_names,
    trim_snippets,
    BadFileError,
    sanitize_virtual_compile_file_paths
)
from downloadViaGit import with_retry_on_error
from ai_service import get_ai_findings

from progress import ProgressTracker


def payload_from_event(event):
    """Get payload from event (sns or raw)."""
    records = event.get("Records")
    if records:
        if len(records) > 1:
            raise NotImplementedError("Wrong amount of records in one event")

        return json.loads(records[0]["body"])

    return event


def prepare_results(raw_results, valid_files, filters=None):
    """Prepare results:
    - remove rules
    - validate filenames
    """
    if not raw_results:
        LOG.warning("Not preparing empty results")
        return ""

    try:
        sarif = json.loads(raw_results)

        sarif = clean_rules(sarif)
        assert_valid_file_names(sarif, valid_files)
        if filters:
            for filter_ in filters:
                sarif = filter_(sarif)

        return json.dumps(sarif)
    except BadFileError:
        # this is unrecoverable error
        raise
    except Exception as e:
        LOG.exception("Error preparing results results as json %s", e)
        return ""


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
        "X-SCAN-ID": args.get("scan_id"),
    }

    params = {
        "source_path": name,
        "scan_id": args.get("scan_id"),
        "repo_id": args.get("repo_id"),
    }

    url = CALLBACK_URL + "?" + urlencode(params)

    if name == "aikido-data":
        url = FETCH_DATA_CALLBACK_URL + "?" + urlencode(params)

    print("🚀 POSTING TO CORE:", url, flush=True)
    
    LOG.debug("Posting result (%d bytes) to %s", len(data), url)
    LOG.debug(data)
    request = Request(url, data=data.encode("utf8"), headers=headers)
    try:
        response = with_retry_on_error(lambda: urlopen(request).read(), max_attempts=3)
        LOG.info("Core response %s", response)

        # only trigger processing when we did not just report aikido-data
        if name != "aikido-data":
            response = urlopen(
                Request(TRIGGER_PROCESSING_URL, data=response, headers=headers),
                timeout=5,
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


def run_semgrep(args, working_dir, valid_files):
    raw_results = run(
        [
            sys.executable, "-m", "semgrep",
            "--sarif",
            "--config", "auto",
            "--metrics", "off",
            "."
        ],
        cwd=working_dir,
    )
    sarif = prepare_results(raw_results, valid_files, filters=[clean_up_rule_id])
    post_to_core(sarif, "semgrep", args)


def run_semgrep_custom(args, working_dir, valid_files):
    # run semgrep custom rules
    raw_results = run(
        [
            "opengrep",
            "--dataflow-traces",
            "--sarif",
            "--config",
            "/var/lib/rules/",
            ".",
        ],
        cwd=working_dir,
    )
    sarif = prepare_results(raw_results, valid_files, filters=[clean_up_rule_id])
    post_to_core(sarif, "semgrep-custom", args)


def run_semgrep_new_custom(args, working_dir, valid_files):
    # run semgrep custom rules with latest semgrep engine
    raw_results = run(
        [
            "semgrep",
            "--dataflow-traces",
            "--sarif",
            "--config",
            "/var/lib/rules_new/",
            "--metrics",
            "off",
            ".",
        ],
        cwd=working_dir,
    )
    sarif = prepare_results(
        raw_results,
        valid_files,
        filters=[clean_up_rule_id, lambda sarif: enlarge_snippets(working_dir, sarif)],
    )
    post_to_core(sarif, "semgrep-custom-v1", args)


def run_semgrep_user_defined(args, working_dir, valid_files, rules_str):
    # run latest semgrep engine with user defined rules
    decoded_rules_str = base64.b64decode(rules_str)
    decompressed_rules_str = zlib.decompress(decoded_rules_str, 32 + zlib.MAX_WBITS)
    rules = json.loads(decompressed_rules_str)

    with tempfile.TemporaryDirectory("_USER_RULES", None, "/tmp") as temp_rules_dir:
        # Write files to temporary folder
        for user_rule_id in rules:
            rule_yaml = rules[user_rule_id]
            f = open(temp_rules_dir + "/rule_" + str(user_rule_id) + ".yaml", "w")
            f.write(rule_yaml)
            f.close()

        raw_results = run(
            [
                "semgrep",
                "--sarif",
                "--config",
                temp_rules_dir,
                "--metrics",
                "off",
                ".",
            ],
            cwd=working_dir,
        )

        sarif = prepare_results(raw_results, valid_files, filters=[clean_up_rule_id])
        post_to_core(sarif, "semgrep-user", args)


def run_checkov(args, working_dir, valid_files):

    # if skip_iac_scan isset and it's 1 we skip checkov
    if args.get("skip_iac_scan", 0) == 1:
        return

    if "checkov" in args.get("self_managed_scanners", []):
        # the user will give their own checkov findings
        # we do not have to do this hsere
        return

    """Checkov has a bug with selecting oytput file name.

    So we stick to default ."""
    FILE_NAME = "results.sarif"
    run(
        [
            "checkov",
            "--skip-framework",
            "secrets",
            "kustomize",
            "sca_image",
            "sca_package",
            "--skip-download",
            "--output",
            "sarif",
            "-d",
            ".",
        ],
        cwd=working_dir,
    )

    raw_results = ""
    try:
        raw_results = open(os.path.join(working_dir, FILE_NAME)).read()
    except Exception as e:
        LOG.exception("Error reading checkov results %s", e)
        return

    sarif = prepare_results(raw_results, valid_files, filters=[
        trim_snippets,
        sanitize_virtual_compile_file_paths(working_dir)
    ])
    post_to_core(sarif, "checkov", args)


def run_njsscan(args, working_dir, valid_files):
    # --missing-controls enables additional checks
    raw_results = run(
        [sys.executable, "-m", "njsscan", "--sarif", "--missing-controls", "."],
        cwd=working_dir,
    )
    sarif = prepare_results(raw_results, valid_files, filters=[trim_snippets])
    post_to_core(sarif, "njsscan", args)


def run_aikido_sast(args, working_dir, valid_files):
    LOG.info("Running aikido sast")
    # only js_dangerous_calls rule for now
    raw_results = run(
        ["node", "/app/sast/index.js", "/app/sast/rules/", "./"],
        cwd=working_dir,
    )
    sarif = prepare_results(raw_results, valid_files)
    post_to_core(sarif, "aikido", args)


def fetch_aikido_data(args, working_dir):
    LOG.info("Fetching aikido data")
    try:
        data = run(
            ["node", "/app/sast/fetchData.js", "./"],
            cwd=working_dir,
        )
        post_to_core(data, "aikido-data", args)
    except Exception as e:
        LOG.exception("Exception on fetch_aikido_data: %s", e)


def generate_fingerprint(finding):
    """Generate a sophisticated fingerprint for AI findings similar to semgrep format."""
    # Create a unique string based on finding properties
    fingerprint_data = f"{finding['file_path']}:{finding['line_number']}:{finding['snippet'].strip()}"
    
    # Generate SHA-256 hash
    hash_object = hashlib.sha256(fingerprint_data.encode('utf-8'))
    hash_hex = hash_object.hexdigest()
    
    # Add a suffix to make it more unique (similar to your example)
    # Using a combination of file path length and line number for the suffix
    suffix = f"{len(finding['file_path'])}_{finding['line_number']}"
    
    return f"{hash_hex}_{suffix}"


def run_ai_scanner(args, working_dir, valid_files):
    """Run AI scanner that analyzes code for AI-related security issues."""
    LOG.info("Running AI scanner")
    print("🚀 AI SCANNER STARTED!", flush=True)


    # Walk through rules_codequality folder and print rule information
    walk_rules_quality_folder()

    # Get AI findings from the service
    ai_findings = ai_service.analyze_pr(working_dir, old_content="", new_content="")

    # Convert AI findings to SARIF format matching the real SARIF structure
    sarif_results = {
        "runs": [
            {
                "tool": {
                    "driver": {
                    "name": "ai-scanner",
                    "rules": [],
                    "semanticVersion": "1.52.0"
                    }
                },
                "results": [],
                "invocations": [
                    {
                        "executionSuccessful": True,
                        "toolExecutionNotifications": []
                    }
                ]
            }
        ],
        "$schema": "https://docs.oasis-open.org/sarif/sarif/v2.1.0/os/schemas/sarif-schema-2.1.0.json",
        "version": "2.1.0"
    }
    
    # Convert each AI finding to SARIF result
    for finding in ai_findings:
        sarif_result = {
            "ruleId": "AIK_AI_no_assignments_in_conditionals",
            "message": {
                "text": finding["reason"]
            },
            "locations": [
                {
                    "physicalLocation": {
                        "region": {
                            "endLine": finding["line_number"],
                            "endColumn": finding["line_length"] + 1,
                            "startLine": finding["line_number"],
                            "snippet": { 
                                "text": finding["snippet"]
                            },
                            "startColumn": 1
                        },
                        "artifactLocation": {
                            "uri": finding["file_path"],
                            "uriBaseId": "%SRCROOT%"
                        }
                    }
                }
            ],
            "properties": [],
            "fingerprints": {
                "matchBasedId/v1": generate_fingerprint(finding)
            }
        }
        sarif_results["runs"][0]["results"].append(sarif_result)
    
    # Convert to JSON string
    raw_results = json.dumps(sarif_results)
    print("🚀 AI valid files", valid_files, flush=True)
    
    # Prepare and post results
    sarif = prepare_results(raw_results, valid_files)
    post_to_core(sarif, "ai-scanner", args)


def handler(raw_event_data, context):
    print("🚀 HANDLER FUNCTION STARTED!", flush=True)
    print(f"📥 Raw event data: {raw_event_data}", flush=True)
    
    # always start by clearing /tmp folder just in case.
    # The only writeable part of the system
    call("rm -rf /tmp/* /tmp/.*", shell=True)

    print("--------- tmp folder cleared", flush=True)

    print_tmp_folder()

    del context  # unused
    event = payload_from_event(raw_event_data)
    LOG.info("Scanning repo ID %s", event.get("repo_id"))

    progress_tracker = ProgressTracker(
        sys_group_id=event.get("sys_group_id"), repository_id=event.get("repo_id")
    )

    LOG.info("processing scan with id [%s]", event.get("scan_id"))

    try:
        start_scanns(event)
    except Exception as e:
        LOG.exception("Exception on start_scanns %s", e)
        progress_tracker.send_failure_event("sast-scan")
        progress_tracker.send_failure_event("iac-scan")
    finally:

        print_tmp_folder()
        clear_tmp_folder()

    print_tmp_folder()

    return {"status": "OK"}


def start_scanns(event):

    scanners = event.get("scanners")
    print("🚀 SCANNERS:", scanners, flush=True)
    skippable_directories = event.get("skippable_directories", [])

    with tempfile.TemporaryDirectory(None, None, "/tmp") as temp_extract_dir:

        LOG.info("Working dir for unzip %s", temp_extract_dir)

        zipFolder = get_scm_repo(event.get("scm_type"), event)

        zipFolder.extract_all_to(temp_extract_dir, skippable_directories)

        # check if a single root folder is present inside of the zip
        # if so, we should use this as working dir
        working_dir = temp_extract_dir
        single_root_folder = zipFolder.find_root(
            event.get("scm_type"), event.get("scm_repo_uid")
        )
        if single_root_folder:
            working_dir = os.path.join(working_dir, single_root_folder)

        LOG.info("Working dir for scans %s", working_dir)

        valid_files = [str(file_name) for file_name in zipFolder.file_pathes()]

        if "default" in scanners:
            # first, collect some data about repo
            fetch_aikido_data(event, working_dir)

            LOG.info("running default scanners")

            run_checkov(event, working_dir, valid_files)
            run_semgrep_custom(event, working_dir, valid_files)
            # run_njsscan(event, working_dir, valid_files) - deprecrated
            # run_semgrep(event, working_dir, valid_files)

        if "aikido" in scanners:
            run_aikido_sast(event, working_dir, valid_files)

        if "semgrep-custom-v1" in scanners:
            run_semgrep_new_custom(event, working_dir, valid_files)

        if "semgrep_user_defined" in scanners:
            run_semgrep_user_defined(
                event, working_dir, valid_files, event.get("semgrep_rules")
            )

        if "ai-scanner" in scanners:
            run_ai_scanner(event, working_dir, valid_files)

def clear_tmp_folder():
    LOG.info("Clearing tmp folder")
    for filename in os.listdir("/tmp"):
        file_path = os.path.join("/tmp", filename)
        try:
            if os.path.isfile(file_path) or os.path.islink(file_path):
                os.unlink(file_path)
            elif os.path.isdir(file_path):
                shutil.rmtree(file_path)
        except Exception as e:
            LOG.error("Failed to delete %s. Reason: %s", file_path, e)
    LOG.info("Clearing tmp folder DONE")


def print_tmp_folder():
    LOG.info("Printing tmp folder")
    for filename in os.listdir("/tmp"):
        file_path = os.path.join("/tmp", filename)

        LOG.info("found: %s. " % (file_path))

    LOG.info("done printing tmp folder")


def walk_rules_quality_folder():
    """Walk through the /var/lib/rules_codequality folder, read YAML files, and extract ID and languages."""
    rules_quality_path = "/var/lib/rules_codequality"
    
    if not os.path.exists(rules_quality_path):
        LOG.warning("Rules AI folder not found at %s", rules_quality_path)
        return
    
    LOG.info("Walking through rules_quality folder: %s", rules_quality_path)
    
    for root, dirs, files in os.walk(rules_quality_path):
        for file in files:
            if file.endswith('.yaml') or file.endswith('.yml'):
                file_path = os.path.join(root, file)
                LOG.info("Processing YAML file: %s", file_path)
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        yaml_content = yaml.safe_load(f)
                    
                    if yaml_content and 'rules' in yaml_content:
                        for rule in yaml_content['rules']:
                            rule_id = rule.get('id', 'NO_ID')
                            languages = rule.get('languages', [])
                            
                            # Convert languages to string for better display
                            if isinstance(languages, list):
                                languages_str = ', '.join(languages)
                            else:
                                languages_str = str(languages)
                            
                            print(f"Rule ID: {rule_id}")
                            print(f"Languages: {languages_str}")
                            print("-" * 50)
                            
                            LOG.info("Rule ID: %s, Languages: %s", rule_id, languages_str)
                    
                except yaml.YAMLError as e:
                    LOG.error("Error parsing YAML file %s: %s", file_path, e)
                except Exception as e:
                    LOG.error("Error reading file %s: %s", file_path, e)


if SENTRY_DSN:
    # we load sentry only if configured
    import sentry_sdk
    from sentry_sdk.integrations.aws_lambda import AwsLambdaIntegration

    sentry_sdk.init(
        dsn=SENTRY_DSN,
        integrations=[AwsLambdaIntegration()],
        traces_sample_rate=SENTRY_TRACES_SAMPLE_RATE,
    )
