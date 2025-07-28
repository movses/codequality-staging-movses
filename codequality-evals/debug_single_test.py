#!/usr/bin/env python3
"""Debug script to test a single rule evaluation."""

import sys
import os
import re
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))

from codequality.pr_analysis import analyze_pr


def parse_markdown_test_case(md_content):
    """Parse markdown test case and extract code."""
    # Extract old and new code
    old_match = re.search(r'## Old Code\s*```\w*\s*(.*?)\s*```', md_content, re.DOTALL)
    old_code = old_match.group(1).strip() if old_match else ""
    
    new_match = re.search(r'## New Code\s*```\w*\s*(.*?)\s*```', md_content, re.DOTALL)
    new_code = new_match.group(1).strip() if new_match else ""
    
    return old_code, new_code


def debug_test_case(test_file_path, expected_rule_id):
    """Debug a specific test case."""
    print(f"🔍 Debugging: {test_file_path}")
    print(f"Expected rule: {expected_rule_id}")
    print("-" * 60)
    
    # Read test case
    with open(test_file_path, 'r') as f:
        content = f.read()
    
    old_code, new_code = parse_markdown_test_case(content)
    
    print(f"Old code length: {len(old_code)} chars")
    print(f"New code length: {len(new_code)} chars")
    
    if len(new_code) > 200:
        print(f"New code preview:\n{new_code[:200]}...")
    else:
        print(f"New code:\n{new_code}")
    
    print("\n" + "="*60)
    
    # Test with just the expected rule
    print(f"🎯 Testing ONLY expected rule: {expected_rule_id}")
    result_single = analyze_pr(
        file_path=f"test.js",
        old_content=old_code,
        new_content=new_code,
        rule_ids=[expected_rule_id]
    )
    
    print(f"Single rule findings: {len(result_single)}")
    for finding in result_single:
        print(f"  ✅ {finding.get('id', 'unknown')}: {finding.get('message', 'no message')[:100]}...")
    
    print("\n" + "="*60)
    
    # Test with all rules 
    print("🌐 Testing with ALL rules:")
    ALL_RULES = [
        "AIK_AI_no_assignments_in_conditionals",
        "AIK_AI_empty_catch", 
        "AIK_AI_ultra_short_var",
        "AIK_AI_deep_indentation",
        "AIK_AI_long_function",
        "AIK_AI_single_responsibility", 
        "AIK_AI_readable_lines_length",
        "AIK_AI_no_comments",
        "AIK_AI_intentful_names",
        "AIK_AI_fail_fast",
        "AIK_AI_overlapping_index",
        "AIK_AI_giant_file"
    ]
    
    result_all = analyze_pr(
        file_path=f"test.js",
        old_content=old_code,
        new_content=new_code,
        rule_ids=ALL_RULES
    )
    
    print(f"All rules findings: {len(result_all)}")
    triggered_rules = set()
    for finding in result_all:
        rule_id = finding.get('id', 'unknown')
        triggered_rules.add(rule_id)
        status = "✅ EXPECTED" if rule_id == expected_rule_id else "⚠️  UNEXPECTED"
        print(f"  {status} {rule_id}: {finding.get('message', 'no message')[:80]}...")
    
    print(f"\n📊 Summary:")
    print(f"  Expected: {expected_rule_id}")
    print(f"  Triggered: {triggered_rules}")
    
    if expected_rule_id in triggered_rules:
        print(f"  ✅ Expected rule triggered")
    else:
        print(f"  ❌ Expected rule MISSING")
    
    unexpected = triggered_rules - {expected_rule_id}
    if unexpected:
        print(f"  ⚠️  Unexpected rules: {unexpected}")
    
    return len(result_single) > 0, unexpected


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python debug_single_test.py <test_file.md> <expected_rule_id>")
        sys.exit(1)
    
    test_file = sys.argv[1]
    expected_rule = sys.argv[2]
    
    debug_test_case(test_file, expected_rule)