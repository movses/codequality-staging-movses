"""Random SARIF helpers."""
import os
import logging as LOG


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
