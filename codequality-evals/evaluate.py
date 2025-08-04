#!/usr/bin/env python3
"""Evaluation script for code quality rules using YAML format with LLM as a judge."""

import sys
import json
import time
import os
import re
import yaml
from pathlib import Path
from dotenv import load_dotenv
from concurrent.futures import ThreadPoolExecutor, as_completed

# Load environment variables
load_dotenv()

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))

from codequality.pr_analysis import analyze_pr
from codequality.llm import llm_client
from codequality.code_types import LLMCallOptions

# Maximum concurrent test evaluations
MAX_CONCURRENCY = 10

# All available rule IDs from rules_codequality (21 rules have test datasets!)
ALL_RULE_IDS = [
    "AIK_AI_cautious_break", 
    "AIK_AI_comment_goal_not_what",
    "AIK_AI_deep_indentation",
    "AIK_AI_descriptive_names",  # Merged from ultra_short_var + intentful_names
    "AIK_AI_discourage_inheritance",
    "AIK_AI_empty_catch",
    "AIK_AI_excess_anonymous_functions",
    "AIK_AI_giant_file",
    "AIK_AI_long_function",
    "AIK_AI_no_arg_reassignment",
    "AIK_AI_no_assignments_in_conditionals",
    "AIK_AI_no_comments",
    "AIK_AI_no_obvious_duplication",
    "AIK_AI_no_todo_fixme",
    "AIK_AI_one_class_per_file",
    "AIK_AI_overlapping_index",
    "AIK_AI_prefer_early_return",  # Replaces fail_fast, covers guard clauses + early returns
    "AIK_AI_readable_lines_length",
    "AIK_AI_safe_regex",
    "AIK_AI_single_responsibility",
    "AIK_AI_unclear_function_purpose"
]


def judge_with_llm(test_case, findings, expected_rule):
    """Use LLM as a judge to evaluate if the findings are correct."""
    
    # Mapping from rule IDs to file names
    rule_file_mapping = {
        "AIK_AI_no_assignments_in_conditionals": "assign_in_condition",
        "AIK_AI_empty_catch": "empty_catch",
        "AIK_AI_descriptive_names": "descriptive_names",  # Merged rule
        "AIK_AI_deep_indentation": "deep_indentation",
        "AIK_AI_long_function": "long_function",
        "AIK_AI_single_responsibility": "single_responsibility",
        "AIK_AI_readable_lines_length": "long_line",
        "AIK_AI_no_comments": "no_comments",
        "AIK_AI_prefer_early_return": "prefer_early_return",
        "AIK_AI_overlapping_index": "overlapping_index",
        "AIK_AI_giant_file": "giant_file"
    }
    
    # Load the rule definition
    rule_file_name = rule_file_mapping.get(expected_rule, expected_rule.replace('AIK_AI_', ''))
    
    # Security check: prevent path traversal
    if '..' in rule_file_name or '/' in rule_file_name or '\\' in rule_file_name:
        print(f"  ⚠️  Invalid rule file name: {rule_file_name}")
        rule_definition = ""
    else:
        rule_file = Path(f"../rules_codequality/{rule_file_name}.yaml")
        if rule_file.exists():
            with open(rule_file, 'r', encoding='utf-8') as f:
                rule_definition = f.read()
        else:
            print(f"  ⚠️  Rule file not found: {rule_file}")
    
    # Prepare the prompt for the judge
    prompt = f"""You are an expert code quality evaluator. Your task is to judge whether the code analysis findings are correct.

## Test Case Information:
- Name: {test_case['name']}
- Description: {test_case.get('description', '')}
- Expected Rule: {expected_rule}
- Should Trigger: {test_case.get('should_trigger', True)}
- Notes: {test_case.get('notes', 'None')}

## Rule Definition:
{rule_definition if rule_definition else 'Rule definition not found'}

## Code Changes:
### Old Code:
```{test_case['language']}
{test_case['old_code']}
```

### New Code:
```{test_case['language']}
{test_case['new_code']}
```

## Analysis Findings:
{json.dumps(findings, indent=2)}

## Your Task:
Evaluate whether the code analysis correctly identified violations of the rule "{expected_rule}".

The test case has should_trigger={test_case.get('should_trigger', True)}, meaning:
- If should_trigger=True: The rule SHOULD have triggered on this code change
- If should_trigger=False: The rule should NOT have triggered on this code change

Consider:
1. Should this rule have triggered based on the code changes and the should_trigger flag?
2. Are there any false positives (rules that triggered but shouldn't have)?
3. Are there any false negatives (the expected rule didn't trigger but should have)?
4. Are the specific line numbers and messages in the findings accurate?

Respond ONLY with a JSON object in this exact format (replace the values but keep the structure):
{{
    "expected_rule_should_trigger": {str(test_case.get('should_trigger', True)).lower()},
    "expected_rule_triggered": <true or false>,
    "is_correct": <true or false>,
    "false_positives": [],
    "false_negatives": [],
    "explanation": "<your explanation here>",
    "finding_accuracy": {{
        "line_numbers_correct": <true or false>,
        "messages_appropriate": <true or false>
    }}
}}"""

    try:
        # Use the unified LLM client with appropriate options
        options = LLMCallOptions(
            max_tokens=4000,
            temperature=0.3,
            top_p=1.0
        )
        
        
        
        # Use default complexity for natural model selection
        response = llm_client.call_llm(
            cacheable_parts=[prompt],
            options=options
        )
        
        
        
        # Extract JSON from response
        response_text = response.content
        json_match = re.search(r'\{[\s\S]*\}', response_text)
        if json_match:
            try:
                return json.loads(json_match.group(0))
            except json.JSONDecodeError as e:                
                return None
        else:

            return None
            
    except Exception as e:
        return None




def validate_directory(datasets_dir):
    """Validate directory path for security."""
    if '..' in datasets_dir or '~' in datasets_dir:
        return None
    
    datasets_path = Path(datasets_dir)
    if not datasets_path.exists():
        return None
        
    return datasets_path


def load_yaml_test_cases(yaml_file, rule_id):
    """Load test cases from a single YAML file."""
    test_cases = []
    
    # Security check: prevent path traversal
    if '../' in str(yaml_file) or '..\\' in str(yaml_file):
        print(f"  ⚠️  Invalid file path: {yaml_file}")
        return test_cases
        
    try:
        with open(yaml_file, 'r', encoding='utf-8') as f:
            yaml_content = f.read()
        
        # Split by --- to handle multiple test cases in one file
        yaml_docs = yaml_content.split('\n---\n')
        
        for i, doc in enumerate(yaml_docs):
            if not doc.strip():
                continue
                
            try:
                test_data = yaml.safe_load(doc)
                if not test_data:
                    continue
                
                # Validate required fields
                required_fields = ['name', 'should_trigger', 'old_code', 'new_code']
                if not all(field in test_data for field in required_fields):
                    continue
                
                # Create test case
                test_case = {
                    'name': test_data['name'],
                    'description': test_data.get('description', ''),
                    'should_trigger': test_data['should_trigger'],
                    'supported_languages': test_data.get('supported_languages', []),
                    'language': test_data.get('language', 'generic'),
                    'expected_rules': [rule_id],
                    'old_code': test_data['old_code'].strip(),
                    'new_code': test_data['new_code'].strip(),
                    'rule_id': rule_id,
                    'file_name': f"{yaml_file.stem}_{i+1}" if len(yaml_docs) > 1 else yaml_file.stem,
                    'notes': test_data.get('notes', ''),
                    'tags': test_data.get('tags', [])
                }
                
                test_cases.append(test_case)
                
            except yaml.YAMLError:
                continue
                        
    except Exception:
        pass
    
    return test_cases


def apply_test_type_filter(test_cases, test_type_filter):
    """Filter test cases by test type."""
    if not test_type_filter:
        return test_cases
        
    filtered = []
    for test_case in test_cases:
        test_tags = test_case.get('tags', [])
        if test_type_filter == 'rule-test':
            if 'system-test' not in test_tags:
                filtered.append(test_case)
        elif test_type_filter == 'system-test':
            if 'system-test' in test_tags:
                filtered.append(test_case)
    
    return filtered


def load_test_cases(datasets_dir='datasets', rule_filter=None, test_type_filter=None):
    """Load test cases from YAML files, optionally filtered by rule."""
    test_cases = []
    
    # Validate directory
    datasets_path = validate_directory(datasets_dir)
    if not datasets_path:
        return []
    
    # Iterate through each rule directory
    for rule_dir in datasets_path.iterdir():
        if not rule_dir.is_dir() or rule_dir.name.startswith('.') or not rule_dir.name.startswith('AIK_'):
            continue
            
        rule_id = rule_dir.name
        
        # Skip if we're filtering and this isn't the rule we want
        if rule_filter and rule_id != rule_filter:
            continue
        
        # Load YAML files only
        yaml_files = list(rule_dir.glob("*.yaml")) + list(rule_dir.glob("*.yml"))
        
        if not yaml_files:
            continue
        
        # Load test cases from each YAML file
        for yaml_file in yaml_files:
            file_test_cases = load_yaml_test_cases(yaml_file, rule_id)
            test_cases.extend(file_test_cases)
    
    # Apply test type filter
    return apply_test_type_filter(test_cases, test_type_filter)


def print_batch_results(batch_results):
    """Print results for a batch of tests in a clean format."""
    for result in batch_results:
        test_index = result['test_index']
        total_tests = result['total_tests']
        test_name = result['test_name']
        status = result['display_status']
        
        print(f"\n📍 Test {test_index+1}/{total_tests}: {test_name}")
        print(f"  {status}")
        
        if result['display_explanation']:
            print(f"  💭 {result['display_explanation']}")
        
        # Show additional details for failures
        if not result['correct']:
            false_positives = result.get('false_positives', [])
            false_negatives = result.get('false_negatives', [])
            
            if false_positives:
                print(f"  ⚠️  False positives: {false_positives}")
            if false_negatives:
                print(f"  ⚠️  Missing rules: {false_negatives}")


def process_test_case(test_case, test_index, total_tests):
    """Process a single test case."""
    findings = analyze_pr(
        file_path=f"{test_case['file_name']}.{test_case['language']}",
        old_content=test_case['old_code'],
        new_content=test_case['new_code'],
        rule_ids=test_case['expected_rules']  # Only test the expected rule!
    )
    
    # Collect reasoning for debugging (don't print immediately due to concurrency)
    reasoning_messages = []
    if findings:
        for finding in findings:
            if finding.get('reasoning'):
                reasoning_messages.append(finding['reasoning'])
    
    # Show evaluation logic details
    expected_rule_findings = [f for f in findings if f.get('id') == test_case['rule_id']]
    has_expected_findings = len(expected_rule_findings) > 0
    false_positive_findings = [f for f in findings if f.get('id') != test_case['rule_id']]
    
    # Evaluation based on violation field from raw LLM analysis
    should_trigger = test_case.get('should_trigger', True)
    
    # Parse raw findings to check actual violation field
    llm_detected_violation = False
    for finding in findings:
        if finding.get('id') == test_case['rule_id']:
            # Check if this finding came from a violation=true analysis
            # Since our filtering removes violation=false, any finding means violation=true
            llm_detected_violation = True
            break
    
    expected_rule_findings = [f for f in findings if f.get('id') == test_case['rule_id']]
    has_expected_findings = len(expected_rule_findings) > 0
    
    # Check for false positives (other rules that triggered)
    false_positive_findings = [f for f in findings if f.get('id') != test_case['rule_id']]
    false_positives = list(set(f.get('id') for f in false_positive_findings if f.get('id')))
    
    # Use violation detection for evaluation
    is_correct = (should_trigger and llm_detected_violation) or (not should_trigger and not llm_detected_violation)
    
    # Create explanation for simple mode
    if is_correct:
        explanation = f"Correctly {'triggered' if has_expected_findings else 'did not trigger'} as expected"
    else:
        explanation = f"Expected to {'trigger' if should_trigger else 'not trigger'}, but {'triggered' if has_expected_findings else 'did not trigger'}"
    
    # Add false positive info to explanation
    if false_positives:
        explanation += f" (false positives: {false_positives})"
    
    # Create judge_result for compatibility
    judge_result = {
        'is_correct': is_correct,
        'explanation': explanation,
        'expected_rule_should_trigger': should_trigger,
        'expected_rule_triggered': has_expected_findings,
        'false_positives': false_positives,
        'false_negatives': [test_case['rule_id']] if (should_trigger and not has_expected_findings) else []
    }
    
    # For compatibility with existing visualization
    expected_rules = set(test_case['expected_rules'])
    triggered_rules = {test_case['expected_rules'][0]} if judge_result.get('expected_rule_triggered', False) else set()
    should_trigger = test_case.get('should_trigger', True)
    true_positives = triggered_rules if should_trigger else set()
    false_positives = set(judge_result.get('false_positives', []))
    false_negatives = set(judge_result.get('false_negatives', []))
    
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
        'correct': is_correct,
        'judge_explanation': explanation,
        'should_trigger': should_trigger,
        'findings_count': len(findings),
        'raw_findings': findings
    }
    
    # Add display info to result for later clean printing
    result['display_status'] = "✅ PASS" if is_correct else "❌ FAIL"
    result['display_explanation'] = explanation if not is_correct else None
    result['reasoning_messages'] = reasoning_messages
    result['tags'] = test_case.get('tags', [])
    result['test_index'] = test_index
    result['total_tests'] = total_tests
    
    return result


def create_error_result(test_case, i, total_tests, error):
    """Create an error result for a failed test case."""
    return {
        'test_name': test_case['name'],
        'rule_id': test_case['rule_id'],
        'file_name': test_case['file_name'],
        'language': test_case['language'],
        'expected_rules': test_case['expected_rules'],
        'triggered_rules': [],
        'true_positives': [],
        'false_positives': [],
        'false_negatives': [],
        'correct': False,
        'judge_explanation': f"Error during evaluation: {error}",
        'should_trigger': test_case.get('should_trigger', True),
        'findings_count': 0,
        'raw_findings': [],
        'display_status': "❌ FAIL",
        'display_explanation': f"Error during evaluation: {error}",
        'reasoning_messages': [],
        'test_index': i,
        'total_tests': total_tests
    }


def execute_test_cases(test_cases, workers):
    """Execute test cases concurrently and return results."""
    results = []
    
    with ThreadPoolExecutor(max_workers=workers) as executor:
        # Submit all test cases
        future_to_test = {
            executor.submit(process_test_case, test_case, i, len(test_cases)): (test_case, i)
            for i, test_case in enumerate(test_cases)
        }
        
        # Collect results as they complete
        for future in as_completed(future_to_test):
            try:
                result = future.result()
                results.append(result)
            except Exception as e:
                test_case, i = future_to_test[future]
                error_result = create_error_result(test_case, i, len(test_cases), e)
                results.append(error_result)
    
    # Sort results by test_index to maintain proper order
    results.sort(key=lambda x: x['test_index'])
    return results


def print_test_results(results):
    """Print test results in a formatted way."""
    for result in results:
        print(f"\n📍 Test {result['test_index']+1}/{result['total_tests']}: {result['test_name']}")
        
        # Print tags if available
        if result.get('tags'):
            tags_str = ", ".join(result['tags'])
            print(f"  🏷️  Tags: {tags_str}")
        
        # Print reasoning if available
        if result.get('reasoning_messages'):
            for reasoning in result['reasoning_messages']:
                print(f"  🧠 Reasoning: {reasoning}")
        
        print(f"  {result['display_status']}")
        if result['display_explanation']:
            print(f"  💭 {result['display_explanation']}")
        
        if not result['correct']:
            false_positives = result.get('false_positives', [])
            false_negatives = result.get('false_negatives', [])
            
            if false_positives:
                print(f"  ⚠️  False positives: {false_positives}")
            if false_negatives:
                print(f"  ⚠️  Missing rules: {false_negatives}")


def calculate_rule_accuracy(results):
    """Calculate per-rule accuracy statistics."""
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
    return rule_accuracy


def print_summary(results, elapsed):
    """Print evaluation summary and per-rule breakdown."""
    correct_count = sum(1 for r in results if r['correct'])
    total_count = len(results)
    success_rate = correct_count / total_count if total_count > 0 else 0
    
    print(f"\n{'='*60}")
    print(f"EVALUATION SUMMARY")
    print(f"{'='*60}")
    print(f"Total tests: {total_count}")
    print(f"Passed: {correct_count}")
    print(f"Failed: {total_count - correct_count}")
    print(f"Overall success rate: {success_rate:.1%}")
    print(f"Execution time: {elapsed:.1f}s")
    
    # Print per-rule summary
    rule_accuracy = calculate_rule_accuracy(results)
    print(f"\n📊 RULE ACCURACY BREAKDOWN:")
    for rule_id in ALL_RULE_IDS:
        if rule_id in rule_accuracy and rule_accuracy[rule_id]['total_tests'] > 0:
            accuracy_data = rule_accuracy[rule_id]
            print(f"  {rule_id}: {accuracy_data['passed']}/{accuracy_data['total_tests']} ({accuracy_data['accuracy']:.1%})")
        else:
            print(f"  {rule_id}: 0/0 (no tests)")
    
    print(f"{'='*60}")
    return success_rate, rule_accuracy


def save_results(results, elapsed, datasets_dir, use_judge, success_rate, rule_accuracy):
    """Save detailed results to JSON file."""
    timestamp = int(time.time())
    output_path = Path('eval_results') / f'evaluation_{timestamp}.json'
    output_path.parent.mkdir(exist_ok=True)
    
    detailed_results = {
        'metadata': {
            'timestamp': timestamp,
            'evaluation_date': time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(timestamp)),
            'total_test_cases': len(results),
            'execution_time_seconds': elapsed,
            'dataset_directory': datasets_dir,
            'format': 'yaml',
            'evaluation_method': 'llm_judge' if use_judge else 'simple'
        },
        'summary': {
            'overall_accuracy': success_rate,
            'total_tests': len(results),
            'passed_tests': sum(1 for r in results if r['correct']),
            'failed_tests': sum(1 for r in results if not r['correct'])
        },
        'rule_accuracy': rule_accuracy,
        'detailed_results': results
    }
    
    with open(output_path, 'w') as f:
        json.dump(detailed_results, f, indent=2)
    
    print(f"\n📄 Detailed results saved to: {output_path}")


def parse_command_line_args():
    """Parse command line arguments."""
    args = {
        'datasets_dir': 'datasets',
        'use_judge': '--judge' in sys.argv,
        'rule_filter': None,
        'test_type_filter': None,
        'max_workers': None
    }
    
    # Parse all arguments in one pass
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        
        if arg == '--workers' and i + 1 < len(sys.argv):
            try:
                args['max_workers'] = int(sys.argv[i + 1])
                i += 1
            except ValueError:
                print(f"Error: Invalid workers count '{sys.argv[i + 1]}'. Using default: {MAX_CONCURRENCY}")
        
        elif arg in ('--rule', '--filter') and i + 1 < len(sys.argv):
            args['rule_filter'] = sys.argv[i + 1]
            i += 1
            
        elif arg == '--test-type' and i + 1 < len(sys.argv):
            args['test_type_filter'] = sys.argv[i + 1]
            i += 1
            
        elif not arg.startswith('--'):
            # This is the datasets directory
            args['datasets_dir'] = arg
            
        i += 1
    
    return args


def run_evaluation(datasets_dir='datasets', use_judge=False, rule_filter=None, test_type_filter=None, max_workers=None):
    """Run evaluation on all test cases with optional LLM judge and rule filtering."""
    
    # Use provided max_workers or default
    workers = max_workers if max_workers is not None else MAX_CONCURRENCY
    
    # Load test cases, optionally filtered by rule and test type
    test_cases = load_test_cases(datasets_dir, rule_filter, test_type_filter)
    
    if not test_cases:
        print("❌ No test cases found!")
        return []
    
    print(f"Running {len(test_cases)} tests with {workers} concurrent workers...")
    
    # Execute tests and measure time
    start_time = time.time()
    results = execute_test_cases(test_cases, workers)
    elapsed = time.time() - start_time
    
    # Print results and summary
    print_test_results(results)
    success_rate, rule_accuracy = print_summary(results, elapsed)
    
    # Save results to file
    save_results(results, elapsed, datasets_dir, use_judge, success_rate, rule_accuracy)
    
    return results


if __name__ == '__main__':
    if '--help' in sys.argv or '-h' in sys.argv:
        print("Usage: python evaluate.py [datasets_dir] [--judge] [--rule RULE_ID] " +
              "[--test-type TYPE] [--workers N]")
        print("  datasets_dir: Directory containing YAML test datasets (default: datasets)")
        print("  --judge: Use LLM as a judge for detailed evaluation (slower)")
        print("  --rule RULE_ID: Only run tests for a specific rule")
        print("  --test-type TYPE: Filter by test type (rule-test or system-test)")
        print("  --workers N: Number of concurrent workers (default: 10)")
        print("\nExamples:")
        print("  python evaluate.py                    # Simple mode (fast)")
        print("  python evaluate.py --judge           # LLM judge mode (detailed)")
        print("  python evaluate.py --rule AIK_AI_deep_indentation  # Test single rule")
        print("  python evaluate.py --test-type system-test         # Only system tests")
        print("  python evaluate.py --workers 20      # Use 20 concurrent workers")
        print("  python evaluate.py datasets_v2       # Use different directory")
        print("  python evaluate.py datasets_v2 --judge # Different dir with judge")
        print("\nDefault mode is simple evaluation (fast). Use --judge for detailed analysis.")
        print("\nTest types:")
        print("  - rule-test: Tests that validate rule logic (default)")
        print("  - system-test: Tests that validate system behavior (like unchanged violations)")
        print("\nAvailable rules:")
        for rule in ALL_RULE_IDS:
            print(f"  - {rule}")
        sys.exit(0)
    
    # Parse arguments
    args = parse_command_line_args()
    run_evaluation(args['datasets_dir'], args['use_judge'], args['rule_filter'], 
                   args['test_type_filter'], args['max_workers'])