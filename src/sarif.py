"""Random SARIF helpers."""

import os
import json
import re

from urllib.parse import unquote

from logger import logger as LOG


def extract_lines(file_name, start_line, end_line):
    """Extract lines from file."""
    start_line = int(start_line)
    end_line = max(int(end_line), start_line)
    lines = open(file_name).readlines()

    result = "".join(lines[start_line - 1 : end_line])
    return result.rstrip()  # trim ending whitespace


def could_be_rendered_helm_chart(file_path):
    # Check file extension
    if file_path.endswith(".yaml") or file_path.endswith(".yml"):
        return True

    # could be
    return False


def extract_snippet(root, location, add_lines_above=0):
    """Extract snippet from local file.

    location - dict from SARIF.runs.results.locations
    add_lines_above - add number of lines before start_line"""
    physical_location = location.get("physicalLocation", {})
    file_name = physical_location.get("artifactLocation", {}).get("uri")

    region = physical_location.get("region", {})
    start_line = region.get("startLine")
    end_line = region.get("endLine", start_line)

    if (not file_name) or (not start_line):
        # can't find file name or start line
        return

    try:
        start_line = int(start_line) - add_lines_above
        full_path = os.path.join(root, file_name)
        return extract_lines(full_path, start_line, end_line)
    except Exception as e:
        LOG.warning("Can't exctract snippet: %s", e)
        return


def fill_snippets(root, sarif):
    """Load SARIF file and fill snippets ."""
    for run in sarif["runs"]:
        for result in run["results"]:
            for location in result["locations"]:
                if (
                    location.get("physicalLocation", {})
                    .get("region", {})
                    .get("snippet")
                ):
                    # skip if there is snippet already
                    continue
                snippet = extract_snippet(root, location)
                if not snippet:
                    # we can't extract snippet
                    continue
                # CAUTION: we modify sarif dict inplace
                location["physicalLocation"]["region"]["snippet"] = snippet

    return sarif


SNIPPET_LINES_BEFORE = 7
MIN_SNIPPET_LINES = 1
ENLARGE_FILE_EXTENSIONS = ["java"]
ENLARGE_RULE_IDS = ["AIK_java_formatted-sql-string"]


def enlarge_snippets(root, sarif):
    """Load SARIF file and add more lines to snippet.
    Only for ENLARGE_FILE_EXTENSIONS file extension."""
    for run in sarif["runs"]:
        for result in run["results"]:
            if result.get("ruleId") not in ENLARGE_RULE_IDS:
                # skip if unknown rule id
                continue

            for location in result["locations"]:
                physical_location = location.get("physicalLocation", {})

                file_name = physical_location.get("artifactLocation", {}).get("uri", "")
                extension = file_name.split(".")[-1]
                if extension not in ENLARGE_FILE_EXTENSIONS:
                    # skip if other extension
                    continue

                current_snippet = (
                    physical_location.get("region", {})
                    .get("snippet", {})
                    .get("text", "")
                )
                if len(current_snippet.splitlines()) > MIN_SNIPPET_LINES:
                    # if snippet is longer than 1 line
                    continue

                snippet = extract_snippet(root, location, SNIPPET_LINES_BEFORE)
                if not snippet:
                    # we can't extract snippet
                    continue

                # CAUTION: we modify sarif dict inplace
                location["physicalLocation"]["region"]["snippet"] = snippet

    return sarif


SNIPPET_MAX_LINES = 8


def trim_snippets(sarif, max_lines=SNIPPET_MAX_LINES):
    """Trim snippet if it longer than SNIPPET_MAX_LINES."""
    for run in sarif["runs"]:
        for result in run["results"]:
            for location in result["locations"]:
                snippet = (
                    location.get("physicalLocation", {})
                    .get("region", {})
                    .get("snippet", {})
                )

                lines = snippet.get("text", "").strip().splitlines()
                if len(lines) > max_lines:
                    half_lines = max_lines // 2
                    new_snippet = (
                        lines[:half_lines]  # first lines
                        + ["..."]  # separate
                        + lines[-half_lines:]  # last lines
                    )
                    # trim to first max_lines lines
                    location["physicalLocation"]["region"]["snippet"] = {
                        "text": "\n".join(new_snippet)
                    }

    return sarif


class BadFileError(ValueError):
    pass


def assert_valid_file_names(sarif, valid_file_names):
    """Check that files inside SARIF file are present in
    file names list.

    Should always return True. Raises BadFileError.

    Double check to verify that on any occasion we don't
    send info from cache or whatever."""
    for run in sarif["runs"]:
        for result in run["results"]:
            for location in result.get("locations", []):
                uri = (
                    location.get("physicalLocation", {})
                    .get("artifactLocation", {})
                    .get("uri")
                )
                if uri == "GLOBAL":
                    # special case for aikido-sast global reports
                    continue

                uri = unquote(uri)
                if uri not in valid_file_names:
                    if not could_be_rendered_helm_chart(uri):
                        # checkov renders some yaml charts to new files,
                        # which we are still interested in!
                        raise BadFileError(
                            f"Unexpecded filename '{uri}' inside SARIF report."
                        )

    return True


def clean_rules(sarif):
    """Clean rules to save space and bandwidth."""
    for run in sarif["runs"]:
        if not run.get("tool", {}).get("driver", {}).get("rules"):
            # can't find rules
            continue
        run["tool"]["driver"]["rules"] = []

    return sarif


AIKIDO_PREFIX = "AIK_"
USER_RULES_PREFIX = "CUSTOM-RULE-"
NJSSCAN_PREFIX = "var.lib.rules.javascript."


def clean_up_rule_id(sarif):
    """Remove prefix from AIK_* rules."""
    for run in sarif["runs"]:
        for result in run["results"]:
            rule_id = result.get("ruleId")
            if USER_RULES_PREFIX in rule_id:
                # remove everything before prefix
                result["ruleId"] = rule_id[rule_id.find(USER_RULES_PREFIX) :]
            elif AIKIDO_PREFIX in rule_id:
                # remove everything before prefix
                result["ruleId"] = rule_id[rule_id.find(AIKIDO_PREFIX) :]
            elif NJSSCAN_PREFIX in rule_id:
                # remove NJSSCAN_PREFIX
                result["ruleId"] = rule_id[
                    (rule_id.find(NJSSCAN_PREFIX) + len(NJSSCAN_PREFIX)) :
                ]

    return sarif


EMPTY_SARIF = json.dumps(
    {
        "runs": [
            {
                "results": [],
                "tool": {"driver": {"name": "aikido"}},
            }
        ]
    }
)


def sanitize_virtual_compile_file_paths(working_dir):
    def sanitize(sarif):
        for run in sarif["runs"]:
            for result in run["results"]:
                for location in result["locations"]:
                    physical_location = location.get("physicalLocation", {})
                    filepath = physical_location.get("artifactLocation", {}).get("uri")
                    sanitized_filepath = sanitize_vcompile_filepath(working_dir, filepath)
                    location["physicalLocation"]["artifactLocation"][
                        "uri"
                    ] = sanitized_filepath

        return sarif

    return sanitize


def sanitize_vcompile_filepath(working_dir, filepath):

    # Checkov replaces some '.' in directory names with 'tmp/tmp<id>/'
    # but the first '.' is replaced by '/', so we can't reliably reconstruct the original filename
    # we use 'aik-v-compile' in the broken filename
    virtual_compile_folder_pattern = r"tmp/(tmp\w+)/"
    replacement = "aik-v-compile/"

    if re.search(virtual_compile_folder_pattern, filepath):
        new_filepath = re.sub(virtual_compile_folder_pattern, replacement, filepath)
        return new_filepath

    # sanitization for second issue where the Helm chart name doesn't match the directory
    if (filepath.endswith('.yaml') or filepath.endswith('.yml')) and 'templates/' in filepath:
        virtual_compile_folder_pattern = r"^(tmp\w+)/"

        if re.search(virtual_compile_folder_pattern, filepath):
            # Probably found a compiled Helm file, find the original
            filepath = re.sub(virtual_compile_folder_pattern, '', filepath)
            return find_file(working_dir, filepath)

    return filepath


# Checkov compiles Helm files before checking them. When the name in the Helm chart
# does not match the name of the directory it is in, the filename reported by Checkov
# will include an extra directory. This extra directory results in a file not found on
# the findings.
#
# For example: say you have a Helm chart with an issue in 'chart/templates/deployment.yaml',
# if the name of the Helm chart is 'my-chart', the output filename of Checkov will be
# 'tmp<rand>/chart/my-chart/templates/deployment.yaml'. The sanitization code tries to find the
# acutal file: 'chart/templates/deployment.yaml' as follows:
#
# 'tmp<rand>/chart/my-chart/templates/deployment.yaml'
#  ^^^^^^^^^                                    ^^^^^
#  in tmp dir?                                  is yaml?
#           ^^^^^^
#           find base dir
#                  ^^^^^^^^
#                  strip extra dir
#           ^^^^^^^        ^^^^^^^^^^^^^^^^^^^^^^^^^^^
#           check if this file actually exists before returning
#
# OR return the original filename reported by Checkov if the sanitized file is not found
def find_file(working_dir, filepath):
    if os.path.exists(filepath):
        return filepath
    else:
        basedir = find_basedir(working_dir, filepath)
        remainder = strip_first_dir_after_basedir(filepath, basedir)

        new_filepath = os.path.join(basedir, remainder)
        if os.path.exists(os.path.join(working_dir, new_filepath)):
            return new_filepath

        return filepath


def find_basedir(working_dir, filepath):
    basedir = filepath

    while basedir != '':
        if os.path.exists(os.path.join(working_dir, basedir)):
            return basedir
        basedir = os.path.dirname(basedir)

    return ''


def strip_first_dir_after_basedir(filepath, basedir):
    if basedir:
        relative_path = os.path.relpath(filepath, basedir)
    else:
        relative_path = filepath

    if relative_path == ".":
        return ""

    path_parts = relative_path.split("/")

    return "/".join(path_parts[1:])
