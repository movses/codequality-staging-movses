#!/usr/bin/env python3
"""Debug rule loading."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent / "src"))

from codequality.rules import get_enabled_rules

rules = get_enabled_rules()
print(f"Total rules loaded: {len(rules)}")

# Find giant_file rule
for rule in rules:
    if rule.id == "AIK_AI_giant_file":
        print(f"\nFound giant_file rule:")
        print(f"  ID: {rule.id}")
        print(f"  Title: {rule.title}")
        print(f"  Prompt: {rule.prompt[:200]}...")
        print(f"  Complexity: {rule.complexity}")
        print(f"  Priority: {rule.priority}")
        print(f"  Confidence threshold: {rule.confidence_threshold}")
        break
else:
    print("giant_file rule not found!")