from patch_parser import parse_unified_diff, parse_single_file_patch


class TestParseUnifiedDiff:
    def test_modified_file_with_hunks(self):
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
        result = parse_unified_diff(diff)
        assert "src/app.py" in result
        assert result["src/app.py"]["all_lines"] is False
        assert 3 in result["src/app.py"]["added_lines"]
        assert 6 in result["src/app.py"]["added_lines"]

    def test_new_file(self):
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
        result = parse_unified_diff(diff)
        assert "new_file.py" in result
        assert result["new_file.py"]["all_lines"] is True

    def test_deleted_file(self):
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
        result = parse_unified_diff(diff)
        assert "old_file.py" not in result

    def test_renamed_file_without_changes(self):
        """Pure rename with no content changes — should be skipped."""
        diff = """diff --git a/old_name.py b/new_name.py
similarity index 100%
rename from old_name.py
rename to new_name.py
"""
        result = parse_unified_diff(diff)
        assert "new_name.py" not in result

    def test_renamed_file_with_changes(self):
        """Renamed file with content changes — should parse the patch."""
        diff = """diff --git a/old_name.py b/new_name.py
similarity index 80%
rename from old_name.py
rename to new_name.py
index abc..def 100644
--- a/old_name.py
+++ b/new_name.py
@@ -1,3 +1,4 @@
 line1
+added_line
 line2
 line3
"""
        result = parse_unified_diff(diff)
        assert "new_name.py" in result
        assert result["new_name.py"]["all_lines"] is False
        assert result["new_name.py"]["added_lines"] == [2]

    def test_multiple_files(self):
        diff = """diff --git a/file1.py b/file1.py
index abc..def 100644
--- a/file1.py
+++ b/file1.py
@@ -1,3 +1,4 @@
 line1
+added
 line2
 line3
diff --git a/file2.py b/file2.py
new file mode 100644
index 0000000..abc1234
--- /dev/null
+++ b/file2.py
@@ -0,0 +1,2 @@
+new1
+new2
diff --git a/file3.py b/file3.py
deleted file mode 100644
index abc..000 100644
--- a/file3.py
+++ /dev/null
@@ -1,2 +0,0 @@
-old1
-old2
"""
        result = parse_unified_diff(diff)
        assert "file1.py" in result
        assert result["file1.py"]["all_lines"] is False
        assert result["file1.py"]["added_lines"] == [2]
        assert "file2.py" in result
        assert result["file2.py"]["all_lines"] is True
        assert "file3.py" not in result

    def test_empty_diff(self):
        result = parse_unified_diff("")
        assert result == {}

    def test_multiple_hunks(self):
        diff = """diff --git a/multi.py b/multi.py
index abc..def 100644
--- a/multi.py
+++ b/multi.py
@@ -1,3 +1,4 @@
 line1
+added_at_2
 line3
 line4
@@ -10,3 +11,4 @@
 line11
+added_at_12
 line13
 line14
"""
        result = parse_unified_diff(diff)
        assert "multi.py" in result
        assert 2 in result["multi.py"]["added_lines"]
        assert 12 in result["multi.py"]["added_lines"]

    def test_mixed_renames_and_modifications(self):
        """Mix of rename, new, deleted, and modified in one diff."""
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
index abc..def 100644
--- a/existing.py
+++ b/existing.py
@@ -5,3 +5,4 @@
 context
+new line
 more context
 end
"""
        result = parse_unified_diff(diff)
        # Pure rename — skipped
        assert "renamed.py" not in result
        # New file — all_lines
        assert result["new_feature.py"]["all_lines"] is True
        # Modified — specific lines
        assert result["existing.py"]["all_lines"] is False
        assert result["existing.py"]["added_lines"] == [6]


class TestParseSingleFilePatch:
    def test_basic_patch(self):
        patch = """@@ -1,3 +1,4 @@
 line1
+added
 line2
 line3
"""
        result = parse_single_file_patch(patch)
        assert result == {"added_lines": [2]}

    def test_multiple_hunks(self):
        patch = """@@ -1,3 +1,4 @@
 line1
+added1
 line3
 line4
@@ -10,3 +11,4 @@
 line11
+added2
 line13
"""
        result = parse_single_file_patch(patch)
        assert result == {"added_lines": [2, 12]}

    def test_empty_patch(self):
        result = parse_single_file_patch("")
        assert result == {"added_lines": []}
