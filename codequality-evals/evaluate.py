#!/usr/bin/env python3
"""Evaluation script for code quality rules using new dataset structure."""

import sys
import json
import time
import os
import re
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))

from codequality.pr_analysis import analyze_pr

# All available rule IDs from rules_codequality
ALL_RULE_IDS = [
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


def parse_markdown_test_case(md_content, rule_id, file_name):
    """Parse markdown test case and extract all information."""
    # Extract title
    title_match = re.search(r'^# (.+)', md_content, re.MULTILINE)
    title = title_match.group(1).strip() if title_match else "Untitled"
    
    # Extract description
    desc_match = re.search(r'## Description\s*\n(.*?)(?=\n## |$)', md_content, re.DOTALL)
    description = desc_match.group(1).strip() if desc_match else ""
    
    # Extract supported languages
    lang_match = re.search(r'## Supported Languages\s*\n((?:- \w+\s*\n?)*)', md_content)
    supported_languages = []
    if lang_match:
        lang_lines = lang_match.group(1).strip().split('\n')
        supported_languages = [line.replace('- ', '').strip() for line in lang_lines if line.strip()]
    
    # Extract old and new code with language detection
    old_match = re.search(r'## Old Code\s*```(\w*)\s*(.*?)\s*```', md_content, re.DOTALL)
    old_code = old_match.group(2).strip() if old_match else ""
    old_language = old_match.group(1).strip() if old_match and old_match.group(1) else ""
    
    new_match = re.search(r'## New Code\s*```(\w*)\s*(.*?)\s*```', md_content, re.DOTALL)
    new_code = new_match.group(2).strip() if new_match else ""
    new_language = new_match.group(1).strip() if new_match and new_match.group(1) else ""
    
    # Determine language from code blocks
    language = "generic"
    if new_language:
        language = new_language
    elif old_language:
        language = old_language
    
    return {
        'title': title,
        'description': description,
        'supported_languages': supported_languages,
        'old_code': old_code,
        'new_code': new_code,
        'language': language,
        'rule_id': rule_id,
        'file_name': file_name
    }


def load_test_cases(datasets_dir='datasets'):
    """Load all test cases from markdown files."""
    test_cases = []
    datasets_path = Path(datasets_dir)
    
    if not datasets_path.exists():
        print(f"❌ Datasets directory {datasets_path} does not exist")
        return []
    
    # Iterate through each rule directory
    for rule_dir in datasets_path.iterdir():
        if not rule_dir.is_dir() or rule_dir.name.startswith('.') or not rule_dir.name.startswith('AIK_'):
            continue
            
        rule_id = rule_dir.name
        print(f"📂 Loading test cases for rule: {rule_id}")
        
        # Find all markdown files in this rule directory
        md_files = list(rule_dir.glob("*.md"))
        
        for md_file in md_files:
            # Load and parse markdown
            with open(md_file, 'r', encoding='utf-8') as f:
                md_content = f.read()
            
            # Parse the markdown file
            test_case_data = parse_markdown_test_case(md_content, rule_id, md_file.stem)
            
            if not test_case_data['old_code'] or not test_case_data['new_code']:
                print(f"  ⚠️  Could not extract code from: {md_file}")
                continue
            
            # Create test case with expected rule being the directory name
            test_case = {
                'name': test_case_data['title'],
                'description': test_case_data['description'],
                'supported_languages': test_case_data['supported_languages'],
                'language': test_case_data['language'],
                'expected_rules': [rule_id],  # Expected rule is always the directory name
                'old_code': test_case_data['old_code'],
                'new_code': test_case_data['new_code'],
                'rule_id': rule_id,
                'file_name': test_case_data['file_name']
            }
            
            test_cases.append(test_case)
            print(f"  ✅ Loaded: {md_file.name}")
    
    return test_cases


def run_evaluation(datasets_dir='datasets'):
    """Run evaluation on all test cases."""
    print(f"🚀 Loading test cases from {datasets_dir}")
    
    # Load all test cases
    test_cases = load_test_cases(datasets_dir)
    
    if not test_cases:
        print("❌ No test cases found!")
        return []
    
    print(f"✅ Loaded {len(test_cases)} test cases")
    
    # Track results
    results = []
    start_time = time.time()
    
    # Process each test case
    for i, test_case in enumerate(test_cases):
        print(f"\n📍 Test {i+1}/{len(test_cases)}: {test_case['name']}")
        
        # Run analysis
        findings = analyze_pr(
            file_path=f"{test_case['file_name']}.{test_case['language']}",
            old_content=test_case['old_code'],
            new_content=test_case['new_code'],
            rule_ids=ALL_RULE_IDS
        )
        
        # Extract rule IDs from findings
        triggered_rules = set()
        for finding in findings:
            rule_id = finding.get('id', '')
            if rule_id:
                triggered_rules.add(rule_id)
        
        # Check results
        expected_rules = set(test_case['expected_rules'])
        
        # Calculate metrics
        true_positives = expected_rules & triggered_rules
        false_positives = triggered_rules - expected_rules
        false_negatives = expected_rules - triggered_rules
        
        is_correct = len(false_positives) == 0 and len(false_negatives) == 0
        
        result = {
            'test_name': test_case['name'],
            'rule_id': test_case['rule_id'],
            'file_name': test_case['file_name'],
            'language': test_case['language'],
            'expected_rules': list(expected_rules),
            'triggered_rules': list(triggered_rules),
            'true_positives': list(true_positives),
            'false_positives': list(false_positives),
            'false_negatives': list(false_negatives),
            'correct': is_correct
        }
        
        results.append(result)
        
        # Print summary
        status = "✅ PASS" if is_correct else "❌ FAIL"
        print(f"  {status}")
        
        if findings:
            print(f"  📊 Found {len(findings)} findings")
        
        if false_positives:
            print(f"  ⚠️  False positives: {false_positives}")
        if false_negatives:
            print(f"  ⚠️  Missing rules: {false_negatives}")
    
    # Calculate overall metrics
    elapsed = time.time() - start_time
    correct_count = sum(1 for r in results if r['correct'])
    total_count = len(results)
    success_rate = correct_count / total_count if total_count > 0 else 0
    
    # Calculate per-rule accuracy
    rule_accuracy = {}
    for rule_id in ALL_RULE_IDS:
        rule_results = [r for r in results if r['rule_id'] == rule_id]
        if rule_results:
            rule_correct = sum(1 for r in rule_results if r['correct'])
            rule_total = len(rule_results)
            rule_accuracy[rule_id] = {
                'total_tests': rule_total,
                'passed': rule_correct,
                'failed': rule_total - rule_correct,
                'accuracy': rule_correct / rule_total if rule_total > 0 else 0,
                'test_details': [
                    {
                        'test_name': r['test_name'],
                        'file_name': r['file_name'],
                        'status': 'PASS' if r['correct'] else 'FAIL',
                        'expected_rules': r['expected_rules'],
                        'triggered_rules': r['triggered_rules'],
                        'true_positives': r['true_positives'],
                        'false_positives': r['false_positives'],
                        'false_negatives': r['false_negatives']
                    }
                    for r in rule_results
                ]
            }
    
    # Print summary
    print(f"\n{'='*60}")
    print(f"EVALUATION SUMMARY")
    print(f"{'='*60}")
    print(f"Total tests: {total_count}")
    print(f"Passed: {correct_count}")
    print(f"Failed: {total_count - correct_count}")
    print(f"Overall success rate: {success_rate:.1%}")
    print(f"Execution time: {elapsed:.1f}s")
    
    # Print per-rule summary
    print(f"\n📊 RULE ACCURACY BREAKDOWN:")
    for rule_id, accuracy_data in rule_accuracy.items():
        if accuracy_data['total_tests'] > 0:
            print(f"  {rule_id}: {accuracy_data['passed']}/{accuracy_data['total_tests']} ({accuracy_data['accuracy']:.1%})")
    
    print(f"{'='*60}")
    
    # Save detailed results with enhanced format
    timestamp = int(time.time())
    output_path = Path('eval_results') / f'evaluation_{timestamp}.json'
    output_path.parent.mkdir(exist_ok=True)
    
    detailed_results = {
        'metadata': {
            'timestamp': timestamp,
            'evaluation_date': time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(timestamp)),
            'total_test_cases': total_count,
            'execution_time_seconds': elapsed,
            'dataset_directory': datasets_dir
        },
        'summary': {
            'overall_accuracy': success_rate,
            'total_tests': total_count,
            'passed_tests': correct_count,
            'failed_tests': total_count - correct_count
        },
        'rule_accuracy': rule_accuracy,
        'detailed_results': results
    }
    
    with open(output_path, 'w') as f:
        json.dump(detailed_results, f, indent=2)
    
    print(f"\n📄 Detailed results saved to: {output_path}")
    
    return results


if __name__ == '__main__':
    datasets_dir = sys.argv[1] if len(sys.argv) > 1 else 'datasets'
    run_evaluation(datasets_dir)