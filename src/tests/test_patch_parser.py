from patch_parser import parse_diff


class TestParseDiff:
    """Tests for parse_diff — translating battle-tested PHP and codequality tests."""

    # ── Status handling (from PHP getChangedLinesSinceLatestScanTest) ──

    def test_new_file_returns_all_lines(self):
        """PHP: test_new_file_returns_all_lines_flag"""
        diff = """diff --git a/new_file.py b/new_file.py
new file mode 100644
index 0000000..abc1234
--- /dev/null
+++ b/new_file.py
@@ -0,0 +1,3 @@
+line 1
+line 2
+line 3
"""
        result = parse_diff(diff)
        assert "new_file.py" in result
        assert result["new_file.py"]["all_lines"] is True
        assert "added_lines" not in result["new_file.py"]

    def test_lone_carriage_return_in_content_line(self):
        """A lone \\r inside a content line must not split it in two; git
        counts it as one line and the hunk header reflects that."""
        diff = ("diff --git a/a.js b/a.js\n"
                "index 47132c2..ebe4eba 100644\n"
                "--- a/a.js\n"
                "+++ b/a.js\n"
                "@@ -1 +1,3 @@\n"
                " clean line\n"
                "+foo\rbar\n"
                "+another\n")
        result = parse_diff(diff)
        assert result["a.js"]["added_lines"] == [2, 3]

    def test_deleted_file_is_skipped(self):
        """PHP: test_deleted_file_is_skipped"""
        diff = """diff --git a/old_file.py b/old_file.py
deleted file mode 100644
index abc1234..0000000
--- a/old_file.py
+++ /dev/null
@@ -1,3 +0,0 @@
-line 1
-line 2
-line 3
"""
        result = parse_diff(diff)
        assert "old_file.py" not in result

    def test_renamed_file_without_content_change_is_skipped(self):
        """PHP: test_renamed_file_without_content_change_is_skipped"""
        diff = """diff --git a/old_name.py b/new_name.py
similarity index 100%
rename from old_name.py
rename to new_name.py
"""
        result = parse_diff(diff)
        assert "new_name.py" not in result
        assert "old_name.py" not in result

    def test_renamed_file_with_content_change_parses_patch(self):
        """PHP: test_renamed_file_with_content_change_parses_patch"""
        diff = """diff --git a/old_name.py b/new_name.py
similarity index 80%
rename from old_name.py
rename to new_name.py
index aaa1111..bbb2222 100644
--- a/old_name.py
+++ b/new_name.py
@@ -20,3 +20,3 @@
 context
-old line
+new line
 context
"""
        result = parse_diff(diff)
        assert "new_name.py" in result
        assert 21 in result["new_name.py"]["added_lines"]
        assert result["new_name.py"]["all_lines"] is False

    def test_modified_file_parses_specific_lines(self):
        """PHP: test_modified_file_parses_patch_for_specific_lines"""
        diff = """diff --git a/modified.py b/modified.py
index aaa1111..bbb2222 100644
--- a/modified.py
+++ b/modified.py
@@ -10,3 +10,4 @@
 context
 context
+added line
 context
"""
        result = parse_diff(diff)
        assert "modified.py" in result
        assert 12 in result["modified.py"]["added_lines"]
        assert result["modified.py"]["all_lines"] is False

    def test_mixed_file_statuses(self):
        """PHP: test_mixed_file_statuses — new, deleted, modified, renamed"""
        diff = """diff --git a/new.py b/new.py
new file mode 100644
index 0000000..abc1234
--- /dev/null
+++ b/new.py
@@ -0,0 +1,1 @@
+content
diff --git a/deleted.py b/deleted.py
deleted file mode 100644
index abc1234..0000000
--- a/deleted.py
+++ /dev/null
@@ -1,1 +0,0 @@
-content
diff --git a/modified.py b/modified.py
index aaa1111..bbb2222 100644
--- a/modified.py
+++ b/modified.py
@@ -80,2 +80,3 @@
 context
+new line
 context
diff --git a/old.py b/renamed_only.py
similarity index 100%
rename from old.py
rename to renamed_only.py
"""
        result = parse_diff(diff)
        assert result["new.py"]["all_lines"] is True
        assert "deleted.py" not in result
        assert "modified.py" in result
        assert "added_lines" in result["modified.py"]
        assert "renamed_only.py" not in result
        assert "old.py" not in result
        assert len(result) == 2

    # ── Hunk parsing (from PHP parsePatchDataProvider) ──

    def test_additions_and_deletions(self):
        """PHP: 'Additions + deletions'"""
        diff = """diff --git a/file.py b/file.py
index aaa1111..bbb2222 100644
--- a/file.py
+++ b/file.py
@@ -2,3 +2,3 @@
 lineA
-lineB
 lineC
+lineD
"""
        result = parse_diff(diff)
        assert result["file.py"]["added_lines"] == [4]

    def test_multiple_hunks(self):
        """PHP: 'Multiple hunks'"""
        diff = """diff --git a/file.py b/file.py
index aaa1111..bbb2222 100644
--- a/file.py
+++ b/file.py
@@ -1,2 +1,2 @@
-line1
+line1_modified

@@ -10,0 +11,2 @@
+newA
+newB
"""
        result = parse_diff(diff)
        assert 1 in result["file.py"]["added_lines"]
        assert 11 in result["file.py"]["added_lines"]
        assert 12 in result["file.py"]["added_lines"]

    def test_complex_real_world_example(self):
        """PHP: 'Complex real-world example' — function context in hunk header"""
        diff = """diff --git a/file.py b/file.py
index aaa1111..bbb2222 100644
--- a/file.py
+++ b/file.py
@@ -80,4 +80,5 @@ function example() {
 context line
-old line 1
-old line 2
+new line 1
+new line 2
+new line 3
 context line
"""
        result = parse_diff(diff)
        assert result["file.py"]["added_lines"] == [81, 82, 83]

    def test_consecutive_additions_and_deletions(self):
        """PHP: 'Consecutive changes'"""
        diff = """diff --git a/file.py b/file.py
index aaa1111..bbb2222 100644
--- a/file.py
+++ b/file.py
@@ -5,5 +5,6 @@
 context
-del1
-del2
-del3
+add1
+add2
+add3
+add4
 context
"""
        result = parse_diff(diff)
        assert result["file.py"]["added_lines"] == [6, 7, 8, 9]

    def test_single_line_change(self):
        """PHP: 'Single line change'"""
        diff = """diff --git a/file.py b/file.py
index aaa1111..bbb2222 100644
--- a/file.py
+++ b/file.py
@@ -42,1 +42,1 @@
-old line
+new line
"""
        result = parse_diff(diff)
        assert result["file.py"]["added_lines"] == [42]

    def test_addition_at_file_start(self):
        """PHP: 'Addition at file start'"""
        diff = """diff --git a/file.py b/file.py
new file mode 100644
index 0000000..abc1234
--- /dev/null
+++ b/file.py
@@ -0,0 +1,2 @@
+first line
+second line
"""
        result = parse_diff(diff)
        assert result["file.py"]["all_lines"] is True

    def test_context_only_no_additions(self):
        """PHP: 'Context only - no additions' — diff with no added lines"""
        diff = """diff --git a/file.py b/file.py
index aaa1111..bbb2222 100644
--- a/file.py
+++ b/file.py
@@ -1,2 +1,2 @@
 line1
 line2
"""
        result = parse_diff(diff)
        # No additions, so either empty or file has empty added_lines
        if "file.py" in result:
            assert result["file.py"]["added_lines"] == []

    def test_only_deletions_no_additions(self):
        """PHP: 'Only deletions - no additions'"""
        diff = """diff --git a/file.py b/file.py
index aaa1111..bbb2222 100644
--- a/file.py
+++ b/file.py
@@ -5,3 +5,0 @@
-lineA
-lineB
-lineC
"""
        result = parse_diff(diff)
        if "file.py" in result:
            assert result["file.py"]["added_lines"] == []

    def test_large_line_numbers(self):
        """PHP: 'Large line numbers'"""
        diff = """diff --git a/file.py b/file.py
index aaa1111..bbb2222 100644
--- a/file.py
+++ b/file.py
@@ -1200,0 +1200,1 @@
+added line
"""
        result = parse_diff(diff)
        assert 1200 in result["file.py"]["added_lines"]

    def test_empty_diff(self):
        """PHP: 'Empty patch'"""
        assert parse_diff("") == {}

    def test_no_newline_at_end(self):
        """PHP: 'No newline at end of file'"""
        diff = """diff --git a/file.py b/file.py
index aaa1111..bbb2222 100644
--- a/file.py
+++ b/file.py
@@ -3,1 +3,2 @@
 old
+new
\\ No newline at end of file
"""
        result = parse_diff(diff)
        assert 4 in result["file.py"]["added_lines"]

    # ── From codequality test_utilities.py (translated to diff format) ──

    def test_modified_with_multiple_hunks_and_context(self):
        """Codequality: test_modified_file_with_hunks"""
        diff = """diff --git a/src/app.py b/src/app.py
index abc1234..def5678 100644
--- a/src/app.py
+++ b/src/app.py
@@ -1,5 +1,6 @@
 import os
 import sys
+import json

 def main():
-    pass
+    print("hello")
"""
        result = parse_diff(diff)
        assert 3 in result["src/app.py"]["added_lines"]
        assert 6 in result["src/app.py"]["added_lines"]
        assert result["src/app.py"]["all_lines"] is False

    def test_multiple_files_mixed_statuses(self):
        """Codequality-style: modified + new + deleted in one diff"""
        diff = """diff --git a/file1.py b/file1.py
index aaa1111..bbb2222 100644
--- a/file1.py
+++ b/file1.py
@@ -1,3 +1,4 @@
 line1
+added
 line2
 line3
diff --git a/file2.py b/file2.py
new file mode 100644
index 0000000..ccc3333
--- /dev/null
+++ b/file2.py
@@ -0,0 +1,2 @@
+new1
+new2
diff --git a/file3.py b/file3.py
deleted file mode 100644
index ddd4444..0000000
--- a/file3.py
+++ /dev/null
@@ -1,2 +0,0 @@
-old1
-old2
"""
        result = parse_diff(diff)
        assert result["file1.py"]["all_lines"] is False
        assert result["file1.py"]["added_lines"] == [2]
        assert result["file2.py"]["all_lines"] is True
        assert "file3.py" not in result

    def test_mixed_renames_and_modifications(self):
        """Combined: pure rename + new file + modified"""
        diff = """diff --git a/old.py b/renamed.py
similarity index 100%
rename from old.py
rename to renamed.py
diff --git a/new_feature.py b/new_feature.py
new file mode 100644
index 0000000..abc1234
--- /dev/null
+++ b/new_feature.py
@@ -0,0 +1,2 @@
+feature line 1
+feature line 2
diff --git a/existing.py b/existing.py
index aaa1111..bbb2222 100644
--- a/existing.py
+++ b/existing.py
@@ -5,3 +5,4 @@
 context
+new line
 more context
 end
"""
        result = parse_diff(diff)
        assert "renamed.py" not in result
        assert result["new_feature.py"]["all_lines"] is True
        assert result["existing.py"]["all_lines"] is False
        assert result["existing.py"]["added_lines"] == [6]

    # ── Edge cases ──

    def test_mode_change_only_no_content(self):
        """chmod change without content modification — should be skipped."""
        diff = """diff --git a/script.sh b/script.sh
old mode 100644
new mode 100755
"""
        result = parse_diff(diff)
        assert "script.sh" not in result or result.get("script.sh", {}).get("added_lines") == []

    def test_binary_file_added(self):
        """Binary file added — pygit2 sees it as added with no hunks."""
        diff = """diff --git a/image.png b/image.png
new file mode 100644
index 0000000..abc1234
Binary files /dev/null and b/image.png differ
"""
        result = parse_diff(diff)
        # New binary file should be marked all_lines
        assert result["image.png"]["all_lines"] is True

    def test_binary_file_modified(self):
        """Binary file modified — no hunks to parse, should be skipped."""
        diff = """diff --git a/image.png b/image.png
index abc1234..def5678 100644
Binary files a/image.png and b/image.png differ
"""
        result = parse_diff(diff)
        if "image.png" in result:
            assert result["image.png"]["added_lines"] == []

    def test_deep_nested_file_path(self):
        """File path with deep nesting."""
        diff = """diff --git a/src/core/models/v2/internal/parser.py b/src/core/models/v2/internal/parser.py
index aaa1111..bbb2222 100644
--- a/src/core/models/v2/internal/parser.py
+++ b/src/core/models/v2/internal/parser.py
@@ -1,1 +1,2 @@
 existing
+new line
"""
        result = parse_diff(diff)
        assert "src/core/models/v2/internal/parser.py" in result
        assert result["src/core/models/v2/internal/parser.py"]["added_lines"] == [2]

    def test_multiple_hunks_far_apart(self):
        """Two hunks with large gap between them."""
        diff = """diff --git a/file.py b/file.py
index aaa1111..bbb2222 100644
--- a/file.py
+++ b/file.py
@@ -1,1 +1,2 @@
 first
+added_near_top
@@ -500,1 +501,2 @@
 middle
+added_near_bottom
"""
        result = parse_diff(diff)
        assert 2 in result["file.py"]["added_lines"]
        assert 502 in result["file.py"]["added_lines"]
        assert len(result["file.py"]["added_lines"]) == 2

    def test_many_files_in_single_diff(self):
        """10 modified files in one diff output."""
        parts = []
        for i in range(10):
            parts.append(f"""diff --git a/file{i}.py b/file{i}.py
index aaa1111..bbb2222 100644
--- a/file{i}.py
+++ b/file{i}.py
@@ -1,1 +1,2 @@
 existing
+added in file{i}
""")
        diff = "".join(parts)
        result = parse_diff(diff)
        assert len(result) == 10
        for i in range(10):
            assert f"file{i}.py" in result
            assert result[f"file{i}.py"]["added_lines"] == [2]

    def test_whitespace_only_diff(self):
        result = parse_diff("   \n\n  ")
        assert result == {}

    def test_nul_byte_in_hunk_content(self):
        """Regression: a NUL inside a hunk body used to raise
        `invalid patch instruction at line N`.

        libgit2 stops at the first NUL, truncating the buffer mid-hunk so the
        last surviving line looks unterminated. Git only sniffs the first 8000
        bytes when classifying a blob as binary, so a file with a NUL past that
        window is diffed as text and the NUL reaches the parser.
        """
        diff = (
            "diff --git a/checks.ex b/checks.ex\n"
            "index 1111111..2222222 100644\n"
            "--- a/checks.ex\n"
            "+++ b/checks.ex\n"
            "@@ -1,1 +1,3 @@\n"
            " ctx\n"
            "+has\x00nul\n"
            "+after_the_nul\n"
        )
        result = parse_diff(diff)
        assert result["checks.ex"]["all_lines"] is False
        # Both added lines survive: the NUL must not cut the hunk short.
        assert result["checks.ex"]["added_lines"] == [2, 3]

    # ── Stress test (from codequality TestBuildGithubStyleDiffStress) ──

    def test_stress_large_diff(self):
        """Stress test: 100 files, each with 50 added lines."""
        import time
        parts = []
        for i in range(100):
            lines = [f"+line_{j}" for j in range(50)]
            hunk_body = "\n".join(lines)
            parts.append(
                f"diff --git a/file{i:03d}.py b/file{i:03d}.py\n"
                f"new file mode 100644\n"
                f"index 0000000..abc{i:04d}\n"
                f"--- /dev/null\n"
                f"+++ b/file{i:03d}.py\n"
                f"@@ -0,0 +1,50 @@\n"
                f"{hunk_body}\n"
            )
        diff = "".join(parts)

        start = time.perf_counter()
        result = parse_diff(diff)
        elapsed = time.perf_counter() - start

        assert len(result) == 100
        for i in range(100):
            assert result[f"file{i:03d}.py"]["all_lines"] is True
        assert elapsed < 2.0, f"parse_diff took {elapsed:.3f}s for 100 files x 50 lines"
