import pygit2


def parse_diff(diff_text: str) -> dict:
    """Parse git diff output into added_lines_since_latest_scan format,

    Mirrors PHP aikido-core patch parser io format and codequality patch hunk parser logic:
    - added files → all_lines: True
    - deleted files → skipped
    - renamed without changes → skipped
    - modified/renamed with changes → extract added line numbers from hunks

    Returns:
        {
            "file.py": {"all_lines": False, "added_lines": [1, 3, 5]},
            "new_file.py": {"all_lines": True},
        }
    """
    if not diff_text or not diff_text.strip():
        return {}

    # libgit2 stops reading at the first NUL, which truncates the buffer mid-hunk
    # and raises "invalid patch instruction". NULs do reach us: git only sniffs the
    # first 8000 bytes when deciding binary, so a NUL past that lands in a text
    # hunk. Dropping them is safe here, NUL is not a line terminator.
    diff = pygit2.Diff.parse_diff(diff_text.replace("\x00", "").encode("utf-8"))

    STATUS_MAP = {
        "A": "added",
        "D": "deleted",
        "R": "renamed",
        "M": "modified",
    }

    changed_lines_per_file = {}

    for patch in diff:
        delta = patch.delta
        filename = delta.new_file.path
        status = STATUS_MAP.get(delta.status_char(), "modified")

        # NEW FILES: Mark for full analysis
        if status == "added":
            changed_lines_per_file[filename] = {"all_lines": True}
            continue

        # DELETED FILES: Skip entirely
        if status == "deleted":
            continue

        # RENAMED FILES: Only analyze if content changed
        if status == "renamed":
            if not patch.hunks:
                continue

        # MODIFIED or RENAMED WITH CHANGES: Parse hunks
        if not patch.hunks:
            continue

        added_lines = []
        for hunk in patch.hunks:
            for line in hunk.lines:
                if line.origin == "+":
                    added_lines.append(line.new_lineno)

        changed_lines_per_file[filename] = {
            "all_lines": False,
            "added_lines": added_lines,
        }

    return changed_lines_per_file
