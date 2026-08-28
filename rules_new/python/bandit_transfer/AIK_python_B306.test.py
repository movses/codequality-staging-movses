import tempfile

# ruleid: AIK_python_B306
tempfile.mktemp("test")
# ok: AIK_python_B306
tempfile.mktemp("test")#noopengrep
