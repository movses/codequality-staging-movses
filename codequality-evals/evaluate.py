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

# Load environment variables
load_dotenv()

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))

from codequality.pr_analysis import analyze_pr
from codequality.llm import llm_client
from codequality.code_types import LLMCallOptions

# All available rule IDs from rules_codequality
ALL_RULE_IDS = [
    "AIK_AI_no_assignments_in_conditionals",
    "AIK_AI_empty_catch", 
    "AIK_AI_descriptive_names",  # Merged from ultra_short_var + intentful_names
    "AIK_AI_deep_indentation",
    "AIK_AI_long_function",
    "AIK_AI_single_responsibility", 
    "AIK_AI_readable_lines_length",
    "AIK_AI_no_comments",
    "AIK_AI_fail_fast",
    "AIK_AI_overlapping_index",
    "AIK_AI_giant_file"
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
        "AIK_AI_fail_fast": "fail_fast",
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
            max_tokens=1000,
            temperature=0.0,
            top_p=1.0
        )
        
        print(f"  🤖 Sending prompt to LLM (length: {len(prompt)} chars)")
        print(f"  📝 Prompt preview: {prompt[:200]}...")
        
        # Call with 'complex' complexity to get the better model for detailed analysis
        response = llm_client.call_llm(
            cacheable_parts=[prompt],
            options=options,
            complexity="complex"
        )
        
        print(f"  🎯 LLM response (length: {len(response.content)} chars)")
        print(f"  📋 Response preview: {response.content[:200]}...")
        
        # Extract JSON from response
        response_text = response.content
        json_match = re.search(r'\{[\s\S]*\}', response_text)
        if json_match:
            try:
                return json.loads(json_match.group(0))
            except json.JSONDecodeError as e:
                print(f"  ⚠️  JSON decode error: {e}")
                print(f"  Response text: {response_text[:200]}...")
                return None
        else:
            print(f"  ⚠️  No JSON found in judge response")
            print(f"  Response text: {response_text[:200]}...")
            return None
            
    except Exception as e:
        print(f"  ❌ LLM API error: {type(e).__name__}: {e}")
        return None




def load_test_cases(datasets_dir='datasets', rule_filter=None):
    """Load test cases from YAML files, optionally filtered by rule."""
    test_cases = []
    
    # Security check: prevent path traversal
    if '..' in datasets_dir or '~' in datasets_dir:
        print(f"❌ Invalid datasets directory: {datasets_dir}")
        return []
        
    datasets_path = Path(datasets_dir)
    
    if not datasets_path.exists():
        print(f"❌ Datasets directory {datasets_path} does not exist")
        return []
    
    print(f"🔍 Loading YAML test cases from {datasets_dir}")
    if rule_filter:
        print(f"🎯 Filtering for rule: {rule_filter}")
    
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
            print(f"  ⚠️  No YAML files found in {rule_dir}")
            continue
        
        rule_test_cases = []
        for yaml_file in yaml_files:
            try:
                # Security check: prevent path traversal
                if '../' in str(yaml_file) or '..\\' in str(yaml_file):
                    print(f"  ⚠️  Invalid file path: {yaml_file}")
                    continue
                    
                # Load YAML file (can contain multiple test cases)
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
                            print(f"  ⚠️  Missing required fields in {yaml_file}:{i+1}")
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
                            'notes': test_data.get('notes', '')
                        }
                        
                        test_cases.append(test_case)
                        rule_test_cases.append(test_case)
                        
                    except yaml.YAMLError as e:
                        print(f"  ❌ YAML parsing error in {yaml_file}:{i+1}: {e}")
                        continue
                        
            except Exception as e:
                print(f"  ❌ Error loading {yaml_file}: {e}")
                continue
        
        # Log summary for this rule
        if rule_test_cases:
            total_files = len(yaml_files)
            print(f"📂 Loading test cases for rule: {rule_id} ({len(rule_test_cases)}/{total_files}) loaded {len(rule_test_cases)} out of {total_files}")
    
    return test_cases


def run_evaluation(datasets_dir='datasets', use_judge=False, rule_filter=None):
    """Run evaluation on all test cases with optional LLM judge and rule filtering."""
    mode = "LLM judge" if use_judge else "simple"
    print(f"🚀 Loading test cases from {datasets_dir} (mode: {mode})")
    if rule_filter:
        print(f"🎯 Filtering for rule: {rule_filter}")
    
    # Load test cases, optionally filtered by rule
    test_cases = load_test_cases(datasets_dir, rule_filter)
    
    if not test_cases:
        print("❌ No test cases found!")
        return []
    
    # Rule filtering is now done in load_test_cases for efficiency
    if rule_filter and not test_cases:
        print(f"❌ No test cases found for rule: {rule_filter}")
        return []
    
    print(f"✅ Loaded {len(test_cases)} test cases")
    
    # Track results
    results = []
    start_time = time.time()
    
    # Process each test case
    for i, test_case in enumerate(test_cases):
        print(f"\n📍 Test {i+1}/{len(test_cases)}: {test_case['name']}")
        
        # Run analysis WITH ONLY THE EXPECTED RULE  
        print(f"  📁 File: {test_case['file_name']}.{test_case['language']}")
        print(f"  📏 Old code: {len(test_case['old_code'])} chars")
        print(f"  📏 New code: {len(test_case['new_code'])} chars")
        print(f"  🎯 Expected rules: {test_case['expected_rules']}")
        
        findings = analyze_pr(
            file_path=f"{test_case['file_name']}.{test_case['language']}",
            old_content=test_case['old_code'],
            new_content=test_case['new_code'],
            rule_ids=test_case['expected_rules']  # Only test the expected rule!
        )
        
        print(f"  📊 Found {len(findings)} findings")
        if findings:
            print(f"  🔍 LLM Findings Details:")
            for i, finding in enumerate(findings, 1):
                print(f"    {i}. Rule: {finding.get('id', 'Unknown')}")
                print(f"       Line: {finding.get('startLine', 'Unknown')}")
                print(f"       Message: {finding.get('reason', 'No message')}")
                if 'reasoning' in finding:
                    print(f"       💭 Reasoning: {finding.get('reasoning', 'No reasoning provided')}")
                print(f"       Snippet: {finding.get('snippet', 'No snippet')}")
                print("       ---")
        
        # Show evaluation logic details
        expected_rule_findings = [f for f in findings if f.get('id') == test_case['rule_id']]
        has_expected_findings = len(expected_rule_findings) > 0
        false_positive_findings = [f for f in findings if f.get('id') != test_case['rule_id']]
        
        print(f"  🎯 Expected rule ({test_case['rule_id']}) findings: {len(expected_rule_findings)}")
        print(f"  ⚡ Has expected findings: {has_expected_findings}")
        print(f"  ⚠️  False positive findings: {len(false_positive_findings)}")
        if false_positive_findings:
            false_positive_rules = list(set(f.get('id') for f in false_positive_findings if f.get('id')))
            print(f"      False positive rules: {false_positive_rules}")
        
        # Evaluate based on mode
        if use_judge:
            # Use LLM as a judge to evaluate the findings
            print(f"  🧠 Asking LLM judge to evaluate...")
            judge_result = judge_with_llm(test_case, findings, test_case['rule_id'])
            
            if judge_result is None:
                # Fallback to simple evaluation if LLM judge fails
                print(f"  ⚠️  LLM judge failed, using fallback evaluation")
                should_trigger = test_case.get('should_trigger', True)
                has_findings = len(findings) > 0
                is_correct = (should_trigger and has_findings) or (not should_trigger and not has_findings)
                judge_result = {
                    'is_correct': is_correct,
                    'explanation': 'Fallback evaluation due to LLM judge failure',
                    'expected_rule_should_trigger': should_trigger,
                    'expected_rule_triggered': has_findings,
                    'false_positives': [],
                    'false_negatives': [test_case['rule_id']] if (should_trigger and not has_findings) else []
                }
            
            # Extract results from judge
            is_correct = judge_result.get('is_correct', False)
            explanation = judge_result.get('explanation', 'No explanation provided')
        else:
            # Simple evaluation mode - check if the EXPECTED rule triggered
            should_trigger = test_case.get('should_trigger', True)
            expected_rule_findings = [f for f in findings if f.get('id') == test_case['rule_id']]
            has_expected_findings = len(expected_rule_findings) > 0
            
            # Check for false positives (other rules that triggered)
            false_positive_findings = [f for f in findings if f.get('id') != test_case['rule_id']]
            false_positives = list(set(f.get('id') for f in false_positive_findings if f.get('id')))
            
            is_correct = (should_trigger and has_expected_findings) or (not should_trigger and not has_expected_findings)
            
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
        
        results.append(result)
        
        # Print summary
        status = "✅ PASS" if is_correct else "❌ FAIL"
        print(f"  {status}")
        if use_judge or not is_correct:  # Show explanation in judge mode or for failures
            print(f"  💭 {explanation}")
        
        if false_positives and use_judge:
            print(f"  ⚠️  False positives: {false_positives}")
        if false_negatives and use_judge:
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
            'dataset_directory': datasets_dir,
            'format': 'yaml',
            'evaluation_method': 'llm_judge' if use_judge else 'simple'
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
    if '--help' in sys.argv or '-h' in sys.argv:
        print("Usage: python evaluate.py [datasets_dir] [--judge] [--rule RULE_ID]")
        print("  datasets_dir: Directory containing YAML test datasets (default: datasets)")
        print("  --judge: Use LLM as a judge for detailed evaluation (slower)")
        print("  --rule RULE_ID: Only run tests for a specific rule")
        print("\nExamples:")
        print("  python evaluate.py                    # Simple mode (fast)")
        print("  python evaluate.py --judge           # LLM judge mode (detailed)")
        print("  python evaluate.py --rule AIK_AI_deep_indentation  # Test single rule")
        print("  python evaluate.py datasets_v2       # Use different directory")
        print("  python evaluate.py datasets_v2 --judge # Different dir with judge")
        print("\nDefault mode is simple evaluation (fast). Use --judge for detailed analysis.")
        print("\nAvailable rules:")
        for rule in ALL_RULE_IDS:
            print(f"  - {rule}")
        sys.exit(0)
    
    # Parse arguments
    datasets_dir = 'datasets'
    use_judge = '--judge' in sys.argv
    rule_filter = None
    
    # Parse rule filter
    for i, arg in enumerate(sys.argv[1:]):
        if arg == '--rule' and i + 2 < len(sys.argv):
            rule_filter = sys.argv[i + 2]
            break
    
    # Parse datasets directory
    for arg in sys.argv[1:]:
        if not arg.startswith('--') and arg != rule_filter:
            datasets_dir = arg
            break
    
    run_evaluation(datasets_dir, use_judge, rule_filter)