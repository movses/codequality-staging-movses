"""Random SARIF helpers."""
import os
import json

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


def extract_snippet(root, location):
    """Extract snippet from local file.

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


SNIPPET_MAX_LINES = 7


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

                lines = snippet.get("text", "").splitlines()
                if len(lines) > max_lines:
                    # trim to first max_lines lines
                    location["physicalLocation"]["region"]["snippet"] = {
                        "text": "\n".join(lines[:max_lines])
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


def clean_up_rule_id(sarif):
    """Remove prefix from AIK_* rules."""
    for run in sarif["runs"]:
        for result in run["results"]:
            rule_id = result.get("ruleId")
            if AIKIDO_PREFIX in rule_id:
                # remove everything before prefix
                result["ruleId"] = rule_id[rule_id.find(AIKIDO_PREFIX) :]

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


def spotbugs_to_sarif(report):
    """Convert gitlabs internal format to sarif."""
    results = []

    for vuln in report.get("vulnerabilities", []):

        loc = vuln.get("location", {})
        location = {
            "physicalLocation": {
                "artifactLocation": {"uri": "file:///" + loc.get("file", "")},
                "region": {
                    "startLine": loc.get("start_line", 0),
                    "endLine": loc.get("end_line", 0),
                },
            },
            "properties": {
                "class": loc.get("class", ""),
                "method": loc.get("method", ""),
            },
        }

        results.append(
            {
                "level": vuln.get("severity", "Medium"),
                "message": {
                    "text": vuln.get("message", ""),
                },
                "locations": [location],
                "ruleId": vuln.get("name", ""),
                "properties": {
                    "confidence": vuln.get("confidence", "Medium"),
                    "description": vuln.get("description", ""),
                },
            }
        )

    return {
        "runs": [
            {
                "results": results,
                "tool": {"driver": {"name": "find_sec_bugs"}},
            }
        ]
    }
