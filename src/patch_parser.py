import re


def parse_unified_diff(diff_output: str) -> dict:
    """Parse full git diff output into added_lines_since_latest_scan format.

    Mirrors the PHP logic in getChangedLinesSinceLatestScan.php:
    1. Split unified diff into per-file entries
    2. Handle each file by status (added, removed, renamed, modified)
    3. Parse patch for modified/renamed-with-changes files

    Returns:
        {
            "file.py": {"all_lines": False, "added_lines": [1, 3, 5]},
            "new_file.py": {"all_lines": True},
        }
    """
    files = _split_diff_into_files(diff_output)
    changed_lines_per_file = {}

    for file_entry in files:
        filename = file_entry["filename"]
        status = file_entry["status"]
        patch = file_entry["patch"]

        # NEW FILES: Mark for full analysis without parsing patch
        if status == "added":
            changed_lines_per_file[filename] = {"all_lines": True}
            continue

        # DELETED FILES: Skip entirely (nothing to analyze)
        if status == "removed":
            continue

        # RENAMED FILES: Only analyze if content changed
        if status == "renamed":
            if not patch:
                continue
            # Renamed WITH content changes — parse the patch below

        # MODIFIED FILES or RENAMED WITH CHANGES: Parse patch
        if not patch:
            continue

        changed_lines = parse_single_file_patch(patch)
        changed_lines_per_file[filename] = changed_lines
        changed_lines_per_file[filename]["all_lines"] = False

    return changed_lines_per_file


def _split_diff_into_files(diff_output: str) -> list:
    """Split a unified diff into per-file entries.

    Returns list of:
        {"filename": str, "status": str, "patch": str or None}

    Status is one of: "added", "removed", "renamed", "modified"
    """
    if not diff_output or not diff_output.strip():
        return []

    files = []
    # Split on "diff --git" boundaries
    parts = re.split(r'^(diff --git .+)$', diff_output, flags=re.MULTILINE)

    # parts[0] is empty or preamble, then alternating: header, content
    i = 1
    while i < len(parts) - 1:
        header = parts[i]
        content = parts[i + 1]
        i += 2

        # Extract filename from "diff --git a/path b/path"
        match = re.search(r' b/(.+)$', header)
        if not match:
            continue
        filename = match.group(1)

        # Determine status from content
        status = "modified"
        if re.search(r'^new file mode', content, re.MULTILINE):
            status = "added"
        elif re.search(r'^deleted file mode', content, re.MULTILINE):
            status = "removed"
        elif re.search(r'^similarity index', content, re.MULTILINE):
            status = "renamed"

        # Extract patch (everything from first @@ onwards)
        patch_match = re.search(r'^(@@.+)', content, re.MULTILINE | re.DOTALL)
        patch = patch_match.group(1) if patch_match else None

        files.append({
            "filename": filename,
            "status": status,
            "patch": patch,
        })

    return files


def parse_single_file_patch(patch: str) -> dict:
    """Parse a single file's unified diff patch.

    Same as PHP's parsePatchForChangedLines.

    Input: patch content for one file (from @@ onwards, no diff --git headers).
    Returns: {"added_lines": [1, 3, 5]}
    """
    lines = patch.split("\n")
    added_lines = []
    current_line_number = 0

    for line in lines:
        hunk_match = re.match(
            r'^@@\s+-\d+(?:,\d+)?\s+\+(\d+)(?:,\d+)?\s+@@', line
        )
        if hunk_match:
            current_line_number = int(hunk_match.group(1))
            continue

        if current_line_number == 0:
            continue

        first_char = line[0] if line else ''

        if first_char == '+' and not line.startswith("+++"):
            added_lines.append(current_line_number)
            current_line_number += 1
        elif first_char == ' ' or first_char == '':
            current_line_number += 1
        elif first_char == '-' and not line.startswith("---"):
            pass

    return {"added_lines": added_lines}
