import re


def parse_unified_diff(diff_output: str) -> dict:
    """Parse full git diff output into added_lines_since_latest_scan format.

    Handles multi-file diffs. Detects new/deleted/modified files.

    Returns:
        {
            "file.py": {"all_lines": False, "added_lines": [1, 3, 5]},
            "new_file.py": {"all_lines": True},
        }
    """
    result = {}
    current_file = None
    current_line_number = 0

    for line in diff_output.split("\n"):
        # File header: diff --git a/path b/path
        if line.startswith("diff --git"):
            match = re.search(r' b/(.+)$', line)
            if match:
                current_file = match.group(1)
                result[current_file] = {"all_lines": False, "added_lines": []}
                current_line_number = 0
            continue

        # New file — mark all lines
        if line.startswith("new file mode") and current_file:
            result[current_file] = {"all_lines": True}
            continue

        # Deleted file — remove from results
        if line.startswith("deleted file mode") and current_file:
            result.pop(current_file, None)
            current_file = None
            continue

        # Hunk header: @@ -old_start,count +new_start,count @@
        hunk_match = re.match(r'^@@\s+-\d+(?:,\d+)?\s+\+(\d+)(?:,\d+)?\s+@@', line)
        if hunk_match:
            current_line_number = int(hunk_match.group(1))
            continue

        if current_line_number == 0 or current_file is None:
            continue
        if current_file in result and result[current_file].get("all_lines"):
            continue

        first_char = line[0] if line else ''

        # Added line (not +++ file header)
        if first_char == '+' and not line.startswith("+++"):
            result[current_file]["added_lines"].append(current_line_number)
            current_line_number += 1
        # Context line
        elif first_char == ' ' or first_char == '':
            current_line_number += 1
        # Deleted line (not --- file header) — don't increment
        elif first_char == '-' and not line.startswith("---"):
            pass

    return result


def parse_single_file_patch(patch: str) -> dict:
    """Parse a single file's unified diff patch (same as core's parsePatchForChangedLines).

    Input: patch content for one file (no diff --git headers).
    Returns: {"added_lines": [1, 3, 5]}
    """
    lines = patch.split("\n")
    added_lines = []
    current_line_number = 0

    for line in lines:
        hunk_match = re.match(r'^@@\s+-\d+(?:,\d+)?\s+\+(\d+)(?:,\d+)?\s+@@', line)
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
