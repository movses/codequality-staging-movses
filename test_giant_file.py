#!/usr/bin/env python3
"""Test giant file rule in isolation."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent / "src"))

from codequality.pr_analysis import analyze_pr

# Read the evaluate.py file
with open("codequality-evals/evaluate.py", "r") as f:
    content = f.read()

print(f"File has {len(content.splitlines())} lines")

# Test with just giant_file rule
findings = analyze_pr(
    "codequality-evals/evaluate.py",
    "",  # old_content (empty for new file)
    content,  # new_content
    ["AIK_AI_giant_file"]  # Just this one rule
)

print(f"\nFindings: {findings}")