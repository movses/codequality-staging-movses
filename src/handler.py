from logger import logger as LOG

import argparse as argp
import subprocess
import tempfile
import json
import os
import shutil
import base64
import zlib
import asyncio
from subprocess import call

from urllib.request import Request, urlopen
from urllib.parse import urlencode

from scm import get_scm_repo
from config import (
    CALLBACK_URL,
    FETCH_DATA_CALLBACK_URL,
    TRIGGER_PROCESSING_URL,
    SENTRY_DSN,
    SENTRY_TRACES_SAMPLE_RATE,
    APP_ENV,
    IS_BATCH,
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

from sendMessageToSqs import push_message_to_sqs
from uploadToS3 import encrypt_and_upload_to_s3
from git_cli import sparse_clone_and_extract, get_diff_output
from patch_parser import parse_unified_diff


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
        "sysGroupId": args["sys_group_id"],
        "X-SCAN-ID": args.get("scan_id"),
        "lambdaCallbackAuth": args.get("callback_jwt"),
    }

    params = {
        "source_path": name,
        "scan_id": args.get("scan_id"),
        "repo_id": args.get("repo_id"),
    }

    url = CALLBACK_URL + "?" + urlencode(params)

    if name == "aikido-data":
        url = FETCH_DATA_CALLBACK_URL + "?" + urlencode(params)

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


def runWithEnv(command, cwd, env, check=False):
    """Wrapper around subprocess with custom environment.

    If check is true, and the process exits with a non-zero exit code,
    a CalledProcessError exception will be raised."""
    LOG.info(command)
    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=cwd,
        env=env,
        check=check,
    )
    if result.stderr:
        LOG.info(result.stderr)

    return result.stdout


def run_opengrep(args, working_dir, valid_files, featureflags):

    command = []
    command.append("opengrep")
    command.append("--dataflow-traces")
    command.append("--sarif")
    command.append("--config")
    command.append("/var/lib/rules/")
    if "enable_pulumi_rules" in featureflags:
        command.append("--config")
        command.append("/var/lib/rules_pulumi/")
    command.append("--timeout")
    if "lower_sast_rule_timeout" in featureflags:
        command.append("5")
    else:
        command.append("9")
    command.append("--max-memory")
    command.append("7000")
    command.append("--allow-rule-timeout-control")
    command.append("--opengrep-ignore-pattern")
    command.append("(noaikido|nosec)")
    command.append(".")

    # run opengrep custom rules
    raw_results = run(
        command,
        cwd=working_dir,
    )
    sarif = prepare_results(raw_results, valid_files, filters=[clean_up_rule_id])
    post_to_core(sarif, "semgrep-custom", args)


def run_semgrep(args, working_dir, valid_files, featureflags):
    """Originally semgrep but now switched to opengrep.
    We will run 2 opengrep instances simultaneously for now. (with feature flag)"""
    command = []
    if "no_semgrep" in featureflags:
        command.append("opengrep")
        command.append("--dataflow-traces")
        command.append("--sarif")
        command.append("--config")
        command.append("/var/lib/rules_new/")
        command.append("--timeout")
        if "lower_sast_rule_timeout" in featureflags:
            command.append("5")
        else:
            command.append("9")
        command.append("--max-memory")
        command.append("7000")
        command.append("--allow-rule-timeout-control")
        command.append("--opengrep-ignore-pattern")
        command.append("(noaikido|nosec)")
        command.append(".")
    else:
        command.append("semgrep")
        command.append("--dataflow-traces")
        command.append("--sarif")
        command.append("--config")
        command.append("/var/lib/rules_new/")
        command.append("--metrics")
        command.append("off")
        command.append(".")

    # run opengrep custom rules
    raw_results = run(
        command,
        cwd=working_dir,
    )
    sarif = prepare_results(
        raw_results,
        valid_files,
        filters=[clean_up_rule_id, lambda sarif: enlarge_snippets(working_dir, sarif)],
    )
    post_to_core(sarif, "semgrep-custom-v1", args)


def run_semgrep_user_defined(args, working_dir, valid_files, rules_str):
    # run latest opengrep engine with user defined rules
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

        command = []
        command.append("opengrep")
        command.append("--dataflow-traces")
        command.append("--sarif")
        command.append("--config")
        command.append(temp_rules_dir)
        command.append("--timeout")
        command.append("9")
        command.append("--max-memory")
        command.append("7000")
        command.append("--allow-rule-timeout-control")
        command.append("--opengrep-ignore-pattern")
        command.append("(noaikido|nosec)")
        command.append(".")

        # run opengrep custom rules
        raw_results = run(
            command,
            cwd=working_dir,
        )

        sarif = prepare_results(raw_results, valid_files, filters=[clean_up_rule_id])
        post_to_core(sarif, "semgrep-user", args)


def run_checkov(args, working_dir, valid_files, featureflags=None):

    # if skip_iac_scan isset and it's 1 we skip checkov
    if args.get("skip_iac_scan", 0) == 1:
        return

    if "checkov" in args.get("self_managed_scanners", []):
        # the user will give their own checkov findings
        # we do not have to do this hsere
        return

    """Checkov has a bug with selecting output file name.

    So we stick to default ."""
    FILE_NAME = "results.sarif"

    env = None
    # Set performance boost environment variables if boost_checkov feature flag is enabled. Needed for large repos.
    if featureflags and "boost_checkov" in featureflags:
        env = os.environ.copy()
        env["RENDER_EDGES_DUPLICATE_ITER_COUNT"] = "2"
        env["RENDER_EDGES_DUPLICATE_PERCENT"] = "50"
        env["RENDER_ASYNC_MAX_WORKERS"] = "100"
        env["AIKIDO_PARALLELIZE_TERRAFORM_MODULE_LOADER"] = "true"
        LOG.info("Checkov performance boost enabled with RENDER_EDGES_DUPLICATE_ITER_COUNT=2 and RENDER_EDGES_DUPLICATE_PERCENT=50")

    command = [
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
    ]

    runWithEnv(
        command,
        cwd=working_dir,
        env=env,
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


def handler(raw_event_data, context):
    # always start by clearing /tmp folder just in case.
    # The only writeable part of the system
    call("rm -rf /tmp/* /tmp/.*", shell=True)

    print_tmp_folder()

    del context  # unused
    event = payload_from_event(raw_event_data)
    LOG.info("Scanning repo ID %s", event.get("repo_id"))
    LOG.info("Scan ID %s", event.get("scan_id"))

    try:
        start_scanns(event)
    except Exception as e:
        LOG.exception("Exception on start_scanns %s", e)
    finally:

        print_tmp_folder()
        clear_tmp_folder()

    print_tmp_folder()

    return {"status": "OK"}


def start_scanns(event):

    scanners = event.get("scanners")
    skippable_directories = event.get("skippable_directories", [])
    featureflags = event.get("featureflags", [])

    with tempfile.TemporaryDirectory(None, None, "/tmp") as temp_extract_dir:

        LOG.info("Working dir for unzip %s", temp_extract_dir)

        zipFolder = get_scm_repo(event.get("scm_type"), event)

        zipFolder.extract_all_to(temp_extract_dir, skippable_directories, featureflags)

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

        if "code-quality-ai" in scanners:
            # we do not want to upload to s3 if we do a full repo scan. Only when there are changed files meaning it's a PR scan.
            if event.get("changed_files") and len(event["changed_files"]) > 0:
                cache_repo_in_s3_for_codequality(zipFolder, event)
            else:
                LOG.info(
                    "No changed files were detected. Repository is not cached in S3 for codequality."
                )

        if "checkov" in scanners:
            # first, collect some data about repo
            # Only do this for full scans, not for CI scans where we only pull changed files (it would report partial info)
            if is_full_scan(event):
                fetch_aikido_data(event, working_dir)

            LOG.info("running checkov scanner")
            run_checkov(event, working_dir, valid_files, featureflags)

        if "semgrep_opengrep" in scanners or "opengrep" in scanners:
            run_opengrep(event, working_dir, valid_files, featureflags)

        if "semgrep_opengrep" in scanners or "semgrep" in scanners:
            run_semgrep(event, working_dir, valid_files, featureflags)

        if "semgrep_user_defined" in scanners:
            run_semgrep_user_defined(
                event, working_dir, valid_files, event.get("semgrep_rules")
            )


def cache_repo_in_s3_for_codequality(zipFolder, event):
    if zipFolder.zip_bytes is None:
        LOG.error("zip_bytes is None, cannot upload to S3. Failing the operation.")

    LOG.info("Uploading zipfolder to S3")
    try:
        BUCKET = os.getenv("S3_BUCKET")
        S3_KEY = f"{event.get('sys_group_id')}/{event.get('scan_id')}/scm-repo-encrypted.zip"
        encrypt_and_upload_to_s3(zipFolder.zip_bytes, BUCKET, S3_KEY)

        # Compute added_lines via git diff for Azure DevOps
        # Skip if already computed during sparse clone download
        if (event.get("scm_type") == "azure_devops"
                and event.get("previous_scan_commit_sha")
                and not event.get("added_lines_since_latest_scan")):
            LOG.info("added_lines not yet computed, falling back to sparse clone for diff")
            try:
                result = sparse_clone_and_extract(
                    params=event,
                    start_sha=event["previous_scan_commit_sha"],
                    end_sha=event["commit_sha"],
                    start_files=[],
                    end_files=[],
                    prev_scan_sha=event["previous_scan_commit_sha"],
                    diff_files=event.get("changed_files", []),
                )
                if result["diff_output"]:
                    added_lines = parse_unified_diff(result["diff_output"])
                    event["added_lines_since_latest_scan"] = added_lines
                    LOG.info("Computed added_lines via fallback diff (%d files)", len(added_lines))
            except Exception as e:
                LOG.warning("Fallback diff computation failed: %s", e)

        # Run the async function in a new event loop
        try:
            success, message = asyncio.run(push_message_to_sqs(event))
            if success:
                LOG.info(f"SQS message sent successfully: {message}")
            else:
                LOG.error(f"Failed to send SQS message: {message}")
        except Exception as e:
            LOG.error(f"Error sending SQS message: {e}")

    except Exception as e:
        LOG.warning("Failed to upload to S3: %s. Continuing with scan...", str(e))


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


def is_full_scan(event):
    if event.get("changed_files") and len(event["changed_files"]) > 0:
        return False

    return True


if __name__ == "__main__":
    # ok this means we are running the script directly (Batch job)
    # we need to parse the args object from the command line
    if IS_BATCH == "true":
        argparse = argp.ArgumentParser(description="SAST")
        argparse.add_argument("--args_object", type=str, required=True, help="Args object json stringified")
        args = argparse.parse_args()
        args_object_str = args.args_object
        # change all '||||' to ' '. (core translates the spaces to '||||' to avoid batch command crashes)
        args_object_str = args_object_str.replace('||||', ' ')
        event = json.loads(args_object_str)
        handler(event, None)


if SENTRY_DSN:
    # we load sentry only if configured
    import sentry_sdk
    from sentry_sdk.integrations.aws_lambda import AwsLambdaIntegration

    if APP_ENV in ["production", "staging"]:
        sentry_sdk.init(
            dsn=SENTRY_DSN,
            integrations=[AwsLambdaIntegration()],
            traces_sample_rate=SENTRY_TRACES_SAMPLE_RATE,
            environment=APP_ENV,
        )
