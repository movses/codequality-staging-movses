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
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "src"))

from codequality.pr_analysis import analyze_pr
from codequality.llm import llm_client
from codequality.code_types import LLMCallOptions

# Import centralized configuration and utilities
from lib.config import MAX_CONCURRENCY, DEFAULT_DATASETS_DIR, get_cached_rule_ids
from lib.utils import validate_directory, validate_file_path

# Centralized rule registry ensures consistency across evaluation system
# This prevents hardcoded rule lists from getting out of sync with actual rules
ALL_RULE_IDS = get_cached_rule_ids()


class TagFilter:
    """Advanced filtering system for granular test case selection.
    
    This class enables sophisticated test filtering based on rule types, languages,
    complexity levels, and other metadata. It's essential for targeted testing
    during development and debugging specific evaluation scenarios.
    """

    def __init__(self, filter_string=None):
        self.filters = {}
        if filter_string:
            self.parse_filters(filter_string)

    def parse_filters(self, filter_string):
        """Parse filter string like 'rule:AIK_AI_no_comments,language:javascript,complexity:basic'"""
        for part in filter_string.split(','):
            if ':' in part:
                key, value = part.split(':', 1)
                key = key.strip()
                value = value.strip()

                if key not in self.filters:
                    self.filters[key] = []
                self.filters[key].append(value)

    def matches(self, test_data):
        """Apply all active filters to determine if test case should be included.
        
        Uses AND logic across filter categories but OR logic within categories,
        enabling flexible selection like 'any JavaScript OR Python test with basic complexity'.
        """
        if not self.filters:
            return True

        for filter_key, filter_values in self.filters.items():
            if filter_key == 'rule':
                test_rules = test_data.get('rules', [])
                if not any(rule in test_rules for rule in filter_values):
                    return False
            elif filter_key == 'language':
                test_languages = test_data.get('languages', [])
                if not any(lang in test_languages for lang in filter_values):
                    return False
            elif filter_key in ['category', 'categories']:
                test_categories = test_data.get('categories', [])
                if not any(cat in test_categories for cat in filter_values):
                    return False
            elif filter_key == 'complexity':
                test_complexity = test_data.get('complexity', 'basic')
                if test_complexity not in filter_values:
                    return False
            elif filter_key == 'source':
                test_sources = test_data.get('sources', [])
                if not any(src in test_sources for src in filter_values):
                    return False
            elif filter_key == 'test_type':
                test_type = test_data.get('test_type', 'single-rule')
                if test_type not in filter_values:
                    return False

        return True


def judge_with_llm(test_case, findings, expected_rule):
    """Use LLM as a judge to evaluate if the findings are correct.
    
    This sophisticated evaluation approach uses a separate LLM to assess whether
    the primary analysis correctly identified code quality issues. It provides
    more nuanced evaluation than simple boolean matching, catching edge cases
    where rules trigger correctly but with poor explanations.
    """

    # Maps rule IDs to their corresponding YAML definition filenames
    # This maintains backwards compatibility with the existing rule naming scheme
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
        "AIK_AI_giant_file": "giant_file",
    }

    # Resolve rule filename: use explicit mapping or strip AIK_AI_ prefix as fallback
    rule_file_name = rule_file_mapping.get(
        expected_rule, expected_rule.replace("AIK_AI_", "")
    )

    # Security: prevent directory traversal attacks in rule filenames
    if ".." in rule_file_name or "/" in rule_file_name or "\\" in rule_file_name:
        print(f"  ⚠️  Invalid rule file name: {rule_file_name}")
        rule_definition = ""
    else:
        rule_file = Path(f"../rules_codequality/{rule_file_name}.yaml")
        if rule_file.exists():
            with open(rule_file, "r", encoding="utf-8") as f:
                rule_definition = f.read()
        else:
            print(f"  ⚠️  Rule file not found: {rule_file}")

    # Prepare the prompt for the judge
    prompt = f"""You are an expert code quality evaluator. Your task is to judge whether the code analysis findings are correct.

## Test Case Information:
- Name: {test_case['name']}
- Description: {test_case.get('description', '')}
- Expected Rule: {expected_rule}
- Expected to Trigger: {test_case.get('expected_rules', {}).get(expected_rule, True)}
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

The test case expects the rule to {'trigger' if test_case.get('expected_rules', {}).get(expected_rule, True) else 'NOT trigger'} on this code change.

Consider:
1. Should this rule have triggered based on the code changes and the expected behavior?
2. Are there any false positives (rules that triggered but shouldn't have)?
3. Are there any false negatives (the expected rule didn't trigger but should have)?
4. Are the specific line numbers and messages in the findings accurate?

Respond ONLY with a JSON object in this exact format (replace the values but keep the structure):
{{
    "expected_rule_should_trigger": {str(test_case.get('expected_rules', {}).get(expected_rule, True)).lower()},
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
        options = LLMCallOptions(max_tokens=4000, temperature=0.3, top_p=1.0)

        # Use default complexity for natural model selection
        response = llm_client.call_llm(
            cacheable_parts=[prompt], options=options)

        # Extract JSON from response
        response_text = response.content
        json_match = re.search(r"\{[\s\S]*\}", response_text)
        if json_match:
            try:
                return json.loads(json_match.group(0))
            except json.JSONDecodeError as e:
                return None
        else:

            return None

    except Exception as e:
        return None


def load_flat_test_cases(datasets_dir=DEFAULT_DATASETS_DIR, tag_filter=None, rule_filter=None):
    """Load and transform YAML test cases into internal evaluation format.
    
    This function bridges the gap between human-readable YAML test definitions
    and the structured data required by the evaluation engine. It handles the
    complexity of supporting both single-rule and multi-rule test formats.
    """
    test_cases = []

    # Validate directory
    datasets_path = validate_directory(datasets_dir)

    if not datasets_path:
        return []

    # Create tag filter
    tag_filter_obj = TagFilter(tag_filter)

    # Load all YAML files from flat structure (including subdirectories)
    yaml_files = list(datasets_path.rglob("*.yaml")) + list(datasets_path.rglob("*.yml"))

    for yaml_file in yaml_files:
        if not validate_file_path(yaml_file):
            continue

        try:
            with open(yaml_file, 'r', encoding='utf-8') as f:
                test_data = yaml.safe_load(f)

            if not test_data:
                continue

            # Apply tag filters
            if not tag_filter_obj.matches(test_data):
                continue

            # Apply legacy rule filter for backward compatibility
            if rule_filter:
                test_rules = test_data.get('rules', [])
                if rule_filter not in test_rules:
                    continue

            # Transform YAML data into internal test case format
            # Multi-rule tests validate multiple rules simultaneously on complex scenarios
            if test_data.get('test_type') == 'multi-rule':
                test_case = {
                    "name": test_data.get("name", yaml_file.stem),
                    "description": test_data.get("description", ""),
                    "should_trigger": None,  # Multi-rule tests use expected_rules_dict instead
                    "supported_languages": test_data.get("languages", []),
                    "language": test_data.get("language", "generic"),
                    "old_code": test_data.get("old_code", "").strip(),
                    "new_code": test_data.get("new_code", "").strip(),
                    "rule_id": None,  # Multi-rule tests don't have a single primary rule
                    "file_name": yaml_file.stem,
                    "notes": test_data.get("notes", ""),
                    "tags": test_data.get("categories", []),
                    "test_type": "multi-rule",
                    "expected_rules_dict": test_data.get("expected_rules", {}),
                }
            else:
                # Single-rule test: focuses on validating one specific rule's behavior
                primary_rule = test_data.get('rules', ['unknown'])[0]
                
                # Extract expected behavior from new expected_rules format
                # This replaces the legacy should_trigger boolean with rule-specific mappings
                expected_rules_dict = test_data.get("expected_rules", {})
                
                # Ensure data consistency: every single-rule test must have its primary rule defined
                # This catches conversion errors and provides safe fallback behavior
                if not expected_rules_dict:
                    print(f"⚠️  Warning: {yaml_file.stem} missing expected_rules, defaulting to True for {primary_rule}")
                    expected_rules_dict = {primary_rule: True}
                elif primary_rule not in expected_rules_dict:
                    print(f"⚠️  Warning: {yaml_file.stem} primary rule {primary_rule} missing from expected_rules, defaulting to True")
                    expected_rules_dict[primary_rule] = True
                
                # Extract the expected trigger behavior for this specific rule
                should_trigger_value = expected_rules_dict.get(primary_rule, True)
                test_case = {
                    "name": test_data.get("name", yaml_file.stem),
                    "description": test_data.get("description", ""),
                    "should_trigger": should_trigger_value,
                    "supported_languages": test_data.get("languages", []),
                    "language": test_data.get("language", "generic"),
                    "expected_rules": [primary_rule],
                    "old_code": test_data.get("old_code", "").strip(),
                    "new_code": test_data.get("new_code", "").strip(),
                    "rule_id": primary_rule,
                    "file_name": yaml_file.stem,
                    "notes": test_data.get("notes", ""),
                    "tags": test_data.get("categories", []),
                    "test_type": "single-rule",
                    "expected_rules_dict": expected_rules_dict,
                }

            test_cases.append(test_case)

        except Exception as e:
            print(f"Error loading {yaml_file}: {e}")
            continue

    return test_cases


def load_test_cases(datasets_dir=DEFAULT_DATASETS_DIR, rule_filter=None, test_type_filter=None, tag_filter=None):
    """Load test cases from flat tag-based YAML files."""
    # Maintained for backwards compatibility - test_type_filter replaced by tag-based filtering
    return load_flat_test_cases(datasets_dir, tag_filter, rule_filter)


def print_batch_results(batch_results):
    """Print results for a batch of tests in a clean format."""
    for result in batch_results:
        test_index = result["test_index"]
        total_tests = result["total_tests"]
        test_name = result["test_name"]
        status = result["display_status"]

        print(f"\n📍 Test {test_index+1}/{total_tests}: {test_name}")
        print(f"  {status}")

        if result["display_explanation"]:
            print(f"  💭 {result['display_explanation']}")

        # Show additional details for failures
        if not result["correct"]:
            false_positives = result.get("false_positives", [])
            false_negatives = result.get("false_negatives", [])

            if false_positives:
                print(f"  ⚠️  False positives: {false_positives}")
            if false_negatives:
                print(f"  ⚠️  Missing rules: {false_negatives}")


def process_test_case(test_case, test_index, total_tests):
    """Execute rule analysis on a test case and evaluate correctness against expected outcomes."""
    # Multi-rule tests run comprehensive analysis; single-rule tests target specific rule validation
    if test_case.get("test_type") == "multi-rule":
        # Run all rules to see what gets triggered
        findings = analyze_pr(
            file_path=f"{test_case['file_name']}.{test_case['language']}",
            old_content=test_case["old_code"],
            new_content=test_case["new_code"],
            rule_ids=[],  # Empty list means run all rules
        )
    else:
        # Single-rule test (existing behavior)
        findings = analyze_pr(
            file_path=f"{test_case['file_name']}.{test_case['language']}",
            old_content=test_case["old_code"],
            new_content=test_case["new_code"],
            # Focus analysis on the specific rule being tested for precise evaluation
            rule_ids=list(test_case["expected_rules_dict"].keys()),
        )

    # Collect LLM reasoning for debugging - deferred printing to avoid thread interference
    reasoning_messages = []
    if findings:
        for finding in findings:
            if finding.get("reasoning"):
                reasoning_messages.append(finding["reasoning"])

    if test_case.get("test_type") == "multi-rule":
        # Evaluate multi-rule test: compare actual triggers against expected behavior for each rule
        triggered_rules = set(f.get("id") for f in findings if f.get("id"))
        expected_rules_dict = test_case["expected_rules_dict"]

        # Validate each rule's behavior individually within the multi-rule context
        correct_predictions = 0
        total_predictions = 0
        explanation_parts = []

        for rule_id, should_trigger in expected_rules_dict.items():
            total_predictions += 1
            rule_triggered = rule_id in triggered_rules
            is_rule_correct = (should_trigger and rule_triggered) or (
                not should_trigger and not rule_triggered
            )

            if is_rule_correct:
                correct_predictions += 1
                explanation_parts.append(f"{rule_id}: ✓")
            else:
                expected_str = "trigger" if should_trigger else "not trigger"
                actual_str = "triggered" if rule_triggered else "did not trigger"
                explanation_parts.append(
                    f"{rule_id}: ✗ (expected {expected_str}, but {actual_str})"
                )

        is_correct = correct_predictions == total_predictions
        explanation = (
            f"Multi-rule test: {correct_predictions}/{total_predictions} correct - "
            + ", ".join(explanation_parts)
        )

        # For compatibility with existing result structure
        false_positives = []
        false_negatives = []

    else:
        # Evaluate single-rule test: focused validation of one rule's behavior
        expected_rule_findings = [
            f for f in findings if f.get("id") == test_case["rule_id"]
        ]
        has_expected_findings = len(expected_rule_findings) > 0
        false_positive_findings = [
            f for f in findings if f.get("id") != test_case["rule_id"]
        ]

        # Extract expected behavior from the new expected_rules format
        should_trigger = test_case.get("should_trigger", True)

        # Determine if LLM detected a violation for the target rule
        # Our pipeline filters out violation=false findings, so presence indicates violation=true
        llm_detected_violation = False
        for finding in findings:
            if finding.get("id") == test_case["rule_id"]:
                llm_detected_violation = True
                break

        # Identify unintended rule triggers that indicate analysis issues
        false_positives = list(
            set(f.get("id") for f in false_positive_findings if f.get("id"))
        )

        # Evaluate correctness: match between expected and actual violation detection
        is_correct = (should_trigger and llm_detected_violation) or (
            not should_trigger and not llm_detected_violation
        )

        # Generate human-readable explanation of test outcome
        if is_correct:
            explanation = f"Correctly {'triggered' if has_expected_findings else 'did not trigger'} as expected"
        else:
            explanation = f"Expected to {'trigger' if should_trigger else 'not trigger'}, but {'triggered' if has_expected_findings else 'did not trigger'}"

        # Include false positive information for debugging rule interference
        if false_positives:
            explanation += f" (false positives: {false_positives})"

        false_negatives = (
            [test_case["rule_id"]]
            if (should_trigger and not has_expected_findings)
            else []
        )

    # Construct evaluation result structure optimized for both single and multi-rule analysis
    # Multi-rule results require different aggregation logic than single-rule tests
    if test_case.get("test_type") == "multi-rule":
        # Multi-rule result structure
        triggered_rule_ids = [f.get("id") for f in findings if f.get("id")]
        expected_rule_ids = list(test_case["expected_rules_dict"].keys())

        result = {
            "test_name": test_case["name"],
            "rule_id": None,  # Multi-rule test
            "file_name": test_case["file_name"],
            "language": test_case["language"],
            "expected_rules": expected_rule_ids,
            "triggered_rules": triggered_rule_ids,
            "true_positives": [],  # Not applicable for multi-rule
            "false_positives": false_positives,
            "false_negatives": false_negatives,
            "correct": is_correct,
            "judge_explanation": explanation,
            "should_trigger": None,  # Not applicable for multi-rule
            "findings_count": len(findings),
            "raw_findings": findings,
            "test_type": "multi-rule",
            "expected_rules_dict": test_case["expected_rules_dict"],
        }
    else:
        # Single-rule result structure (existing)
        expected_rules = set(test_case["expected_rules_dict"])
        triggered_rules = {test_case["rule_id"]
                           } if has_expected_findings else set()
        should_trigger = test_case.get("should_trigger", True)
        true_positives = triggered_rules if should_trigger else set()

        result = {
            "test_name": test_case["name"],
            "rule_id": test_case["rule_id"],
            "file_name": test_case["file_name"],
            "language": test_case["language"],
            "expected_rules": list(expected_rules),
            "triggered_rules": list(triggered_rules),
            "true_positives": list(true_positives),
            "false_positives": false_positives,
            "false_negatives": false_negatives,
            "correct": is_correct,
            "judge_explanation": explanation,
            "should_trigger": should_trigger,
            "findings_count": len(findings),
            "raw_findings": findings,
            "test_type": "single-rule",
        }

    # Add display info to result for later clean printing
    result["display_status"] = "✅ PASS" if is_correct else "❌ FAIL"
    result["display_explanation"] = explanation if not is_correct else None
    result["reasoning_messages"] = reasoning_messages
    result["tags"] = test_case.get("tags", [])
    result["test_index"] = test_index
    result["total_tests"] = total_tests

    return result


def create_error_result(test_case, i, total_tests, error):
    """Create an error result for a failed test case."""
    return {
        "test_name": test_case["name"],
        "rule_id": test_case["rule_id"],
        "file_name": test_case["file_name"],
        "language": test_case["language"],
        "expected_rules": list(test_case.get("expected_rules_dict", {}).keys()),
        "triggered_rules": [],
        "true_positives": [],
        "false_positives": [],
        "false_negatives": [],
        "correct": False,
        "judge_explanation": f"Error during evaluation: {error}",
        "should_trigger": test_case.get("should_trigger", True),
        "findings_count": 0,
        "raw_findings": [],
        "display_status": "❌ FAIL",
        "display_explanation": f"Error during evaluation: {error}",
        "reasoning_messages": [],
        "test_index": i,
        "total_tests": total_tests,
    }


def execute_test_cases(test_cases, workers):
    """Orchestrate parallel test execution while maintaining result ordering.
    
    Concurrency is essential for evaluation performance - single-threaded execution
    of hundreds of test cases with LLM analysis would take hours. The ThreadPoolExecutor
    ensures efficient resource utilization while preserving deterministic result ordering.
    """
    results = []

    with ThreadPoolExecutor(max_workers=workers) as executor:
        # Submit all test cases
        future_to_test = {
            executor.submit(process_test_case, test_case, i, len(test_cases)): (
                test_case,
                i,
            )
            for i, test_case in enumerate(test_cases)
        }

        # Collect results as they complete
        for future in as_completed(future_to_test):
            try:
                result = future.result()
                results.append(result)
            except Exception as e:
                test_case, i = future_to_test[future]
                error_result = create_error_result(
                    test_case, i, len(test_cases), e)
                results.append(error_result)

    # Preserve original test ordering despite concurrent execution for consistent reporting
    results.sort(key=lambda x: x["test_index"])
    return results


def print_test_results(results):
    """Print test results in a formatted way."""
    for result in results:
        print(
            f"\n📍 Test {result['test_index'] + 1}/{result['total_tests']}: {result['test_name']}"
        )

        # Print test type
        if result.get("test_type") == "multi-rule":
            print(
                f"  📋 Multi-rule test ({len(result.get('expected_rules_dict', {}))}/{len(ALL_RULE_IDS)} rules)"
            )

        # Print tags if available
        if result.get("tags"):
            tags_str = ", ".join(result["tags"])
            print(f"  🏷️  Tags: {tags_str}")

        # Print reasoning if available
        if result.get("reasoning_messages"):
            for reasoning in result["reasoning_messages"]:
                print(f"  🧠 Reasoning: {reasoning}")

        print(f"  {result['display_status']}")
        if result["display_explanation"]:
            print(f"  💭 {result['display_explanation']}")

        # For multi-rule tests, show detailed breakdown
        if result.get("test_type") == "multi-rule" and result.get(
            "expected_rules_dict"
        ):
            triggered_rules = set(result.get("triggered_rules", []))
            print(f"  📊 Rule breakdown:")
            for rule_id, should_trigger in result["expected_rules_dict"].items():
                rule_triggered = rule_id in triggered_rules
                status = (
                    "✓"
                    if (should_trigger and rule_triggered)
                    or (not should_trigger and not rule_triggered)
                    else "✗"
                )
                expected = "should trigger" if should_trigger else "should not trigger"
                actual = "triggered" if rule_triggered else "did not trigger"
                print(f"    {status} {rule_id}: {expected}, {actual}")

        if not result["correct"]:
            false_positives = result.get("false_positives", [])
            false_negatives = result.get("false_negatives", [])

            if false_positives:
                print(f"  ⚠️  False positives: {false_positives}")
            if false_negatives:
                print(f"  ⚠️  Missing rules: {false_negatives}")


def calculate_rule_accuracy(results):
    """Calculate per-rule accuracy statistics, extracting individual rule outcomes from both single-rule and multi-rule tests.
    
    This provides a comprehensive view of each rule's performance across different test scenarios,
    enabling identification of rules that may need improvement or additional test coverage.
    """
    rule_accuracy = {}

    for rule_id in ALL_RULE_IDS:
        rule_outcomes = []

        # Aggregate single-rule test outcomes
        single_rule_results = [r for r in results if r["rule_id"] == rule_id]
        for r in single_rule_results:
            rule_outcomes.append({
                "test_name": r["test_name"],
                "file_name": r["file_name"],
                "status": "PASS" if r["correct"] else "FAIL",
                "expected_rules": r["expected_rules"],
                "triggered_rules": r["triggered_rules"],
                "true_positives": r["true_positives"],
                "false_positives": r["false_positives"],
                "false_negatives": r["false_negatives"],
                "test_type": "single-rule"
            })

        # Extract this rule's individual performance from multi-rule scenarios
        multi_rule_results = [r for r in results if r.get("test_type") == "multi-rule" and r.get("expected_rules_dict")]
        for r in multi_rule_results:
            expected_rules_dict = r["expected_rules_dict"]
            if rule_id in expected_rules_dict:
                triggered_rules = set(r.get("triggered_rules", []))
                should_trigger = expected_rules_dict[rule_id]
                rule_triggered = rule_id in triggered_rules
                is_correct = (should_trigger and rule_triggered) or (not should_trigger and not rule_triggered)

                rule_outcomes.append({
                    "test_name": f"{r['test_name']} ({rule_id})",
                    "file_name": r["file_name"],
                    "status": "PASS" if is_correct else "FAIL",
                    "expected_rules": [rule_id] if should_trigger else [],
                    "triggered_rules": [rule_id] if rule_triggered else [],
                    "true_positives": [rule_id] if (should_trigger and rule_triggered) else [],
                    "false_positives": [],
                    "false_negatives": [rule_id] if (should_trigger and not rule_triggered) else [],
                    "test_type": "multi-rule"
                })

        if rule_outcomes:
            rule_correct = sum(1 for outcome in rule_outcomes if outcome["status"] == "PASS")
            rule_total = len(rule_outcomes)
            rule_accuracy[rule_id] = {
                "total_tests": rule_total,
                "passed": rule_correct,
                "failed": rule_total - rule_correct,
                "accuracy": rule_correct / rule_total if rule_total > 0 else 0,
                "test_details": rule_outcomes,
            }

    return rule_accuracy


def print_summary(results, elapsed):
    """Print comprehensive evaluation summary with per-rule performance breakdown.
    
    Aggregates results from both single-rule and multi-rule tests to provide
    accurate overall success rates and identify problematic rules.
    """
    # Aggregate all rule evaluations across test types for comprehensive accuracy metrics
    rule_accuracy = calculate_rule_accuracy(results)

    total_rule_outcomes = sum(accuracy["total_tests"] for accuracy in rule_accuracy.values())
    passed_rule_outcomes = sum(accuracy["passed"] for accuracy in rule_accuracy.values())
    failed_rule_outcomes = total_rule_outcomes - passed_rule_outcomes
    success_rate = passed_rule_outcomes / total_rule_outcomes if total_rule_outcomes > 0 else 0

    print(f"\n{'='*60}")
    print(f"EVALUATION SUMMARY")
    print(f"{'='*60}")
    print(f"Total rule outcomes: {total_rule_outcomes}")
    print(f"Passed: {passed_rule_outcomes}")
    print(f"Failed: {failed_rule_outcomes}")
    print(f"Overall success rate: {success_rate:.1%}")
    print(f"Execution time: {elapsed:.1f}s")

    # Show breakdown of test types
    single_rule_tests = len([r for r in results if r.get("test_type") != "multi-rule"])
    multi_rule_tests = len([r for r in results if r.get("test_type") == "multi-rule"])
    print(f"Test breakdown: {single_rule_tests} single-rule + {multi_rule_tests} multi-rule tests")

    # Print per-rule summary
    print(f"\n📊 RULE ACCURACY BREAKDOWN:")
    for rule_id in ALL_RULE_IDS:
        if rule_id in rule_accuracy and rule_accuracy[rule_id]["total_tests"] > 0:
            accuracy_data = rule_accuracy[rule_id]
            print(
                f"  {rule_id}: {accuracy_data['passed']}/{accuracy_data['total_tests']} ({accuracy_data['accuracy']:.1%})"
            )
        else:
            print(f"  {rule_id}: 0/0 (no tests)")

    print(f"{'='*60}")
    return success_rate, rule_accuracy


def save_results(
    results, elapsed, datasets_dir, use_judge, success_rate, rule_accuracy, token_stats
):
    """Save detailed results to JSON file."""
    timestamp = int(time.time())
    output_path = Path("eval_results") / f"evaluation_{timestamp}.json"
    output_path.parent.mkdir(exist_ok=True)

    detailed_results = {
        "metadata": {
            "timestamp": timestamp,
            "evaluation_date": time.strftime(
                "%Y-%m-%d %H:%M:%S", time.localtime(timestamp)
            ),
            "total_test_cases": len(results),
            "execution_time_seconds": elapsed,
            "dataset_directory": datasets_dir,
            "format": "yaml",
            "evaluation_method": "llm_judge" if use_judge else "simple",
            "token_stats": token_stats,
        },
        "summary": {
            "overall_accuracy": success_rate,
            "total_tests": len(results),
            "passed_tests": sum(1 for r in results if r["correct"]),
            "failed_tests": sum(1 for r in results if not r["correct"]),
        },
        "rule_accuracy": rule_accuracy,
        "detailed_results": results,
    }

    with open(output_path, "w") as f:
        json.dump(detailed_results, f, indent=2)

    print(f"\n📄 Detailed results saved to: {output_path}")


def parse_command_line_args():
    """Parse command line arguments."""
    args = {
        "datasets_dir": DEFAULT_DATASETS_DIR,
        "use_judge": "--judge" in sys.argv,
        "rule_filter": None,
        "test_type_filter": None,
        "tag_filter": None,
        "max_workers": None,
    }

    # Parse all arguments in one pass
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]

        if arg == "--workers" and i + 1 < len(sys.argv):
            try:
                args["max_workers"] = int(sys.argv[i + 1])
                i += 1
            except ValueError:
                print(
                    f"Error: Invalid workers count '{sys.argv[i + 1]}'. Using default: {MAX_CONCURRENCY}"
                )

        elif arg in ("--rule", "--filter") and i + 1 < len(sys.argv):
            args["rule_filter"] = sys.argv[i + 1]
            i += 1

        elif arg == "--test-type" and i + 1 < len(sys.argv):
            args["test_type_filter"] = sys.argv[i + 1]
            i += 1

        elif arg == "--tags" and i + 1 < len(sys.argv):
            args["tag_filter"] = sys.argv[i + 1]
            i += 1

        elif not arg.startswith("--"):
            # This is the datasets directory
            args["datasets_dir"] = arg

        i += 1

    return args


def run_evaluation(
    datasets_dir=DEFAULT_DATASETS_DIR,
    use_judge=False,
    rule_filter=None,
    test_type_filter=None,
    tag_filter=None,
    max_workers=None,
):
    """Execute comprehensive rule evaluation using the standardized expected_rules format.
    
    This function orchestrates the entire evaluation pipeline: loading YAML test cases,
    running rule analysis, and computing accuracy metrics. It supports both single-rule
    and multi-rule test scenarios with the new expected_rules format that replaced should_trigger.
    """

    # Use provided max_workers or default
    workers = max_workers if max_workers is not None else MAX_CONCURRENCY

    # Load test cases using the new expected_rules format with optional filtering
    test_cases = load_test_cases(datasets_dir, rule_filter, test_type_filter, tag_filter)

    if not test_cases:
        print("❌ No test cases found!")
        return []

    # Print loading summary
    print(f"Loading test cases from {datasets_dir}...")
    print(f"\nLoaded {len(test_cases)} test cases")

    # Count by test type
    single_rule_count = len([tc for tc in test_cases if tc.get('test_type') != 'multi-rule'])
    multi_rule_count = len([tc for tc in test_cases if tc.get('test_type') == 'multi-rule'])
    print(f"  Single-rule tests: {single_rule_count}")
    print(f"  Multi-rule tests: {multi_rule_count}")

    # Aggregate rule coverage across both single-rule and multi-rule tests
    rule_counts = {}
    for tc in test_cases:
        if tc.get('test_type') == 'multi-rule':
            for rule in tc.get('expected_rules_dict', {}).keys():
                rule_counts[rule] = rule_counts.get(rule, 0) + 1
        else:
            rule = tc.get('rule_id')
            if rule:
                rule_counts[rule] = rule_counts.get(rule, 0) + 1

    if rule_counts:
        print(f"\nTests by rule:")
        for rule, count in sorted(rule_counts.items()):
            print(f"  {rule}: {count}")

    print(f"\nRunning {len(test_cases)} tests with {workers} concurrent workers...")

    # Run parallel evaluation and measure execution time
    start_time = time.time()
    results = execute_test_cases(test_cases, workers)
    elapsed = time.time() - start_time

    # Print results and summary
    print_test_results(results)
    success_rate, rule_accuracy = print_summary(results, elapsed)

    # Retrieve LLM token usage statistics for cost and performance analysis
    token_stats = llm_client.get_token_stats()

    # Save results to file
    save_results(results, elapsed, datasets_dir,
                 use_judge, success_rate, rule_accuracy, token_stats)

    # Display token metrics with cyberpunk style
    from lib.eval_utils import print_token_metrics
    if token_stats['total_calls'] > 0:
        token_metrics_data = {'metadata': {'token_stats': token_stats}}
        print_token_metrics(token_metrics_data)

    return results


if __name__ == "__main__":
    if "--help" in sys.argv or "-h" in sys.argv:
        print(
            "Usage: python evaluate.py [datasets_dir] [--judge] [--rule RULE_ID] [--test-type TYPE] [--tags TAGS] [--workers N]"
        )
        print(
            "  datasets_dir: Directory containing YAML test datasets (default: datasets)"
        )
        print("  --judge: Use LLM as a judge for detailed evaluation (slower)")
        print("  --rule RULE_ID: Only run tests for a specific rule")
        print(
            "  --test-type TYPE: Filter by test type (rule-test, system-test, or multi-rule)"
        )
        print("  --tags TAGS: Filter by tags (e.g., 'rule:AIK_AI_no_comments,complexity:basic')")
        print("  --workers N: Number of concurrent workers (default: 10)")
        print("\nExamples:")
        print("  python evaluate.py                    # Simple mode (fast)")
        print("  python evaluate.py --judge           # LLM judge mode (detailed)")
        print("  python evaluate.py --rule AIK_AI_deep_indentation  # Test single rule")
        print(
            "  python evaluate.py --test-type system-test         # Only system tests"
        )
        print(
            "  python evaluate.py --test-type multi-rule          # Only multi-rule tests"
        )
        print("  python evaluate.py --workers 20      # Use 20 concurrent workers")
        print("  python evaluate.py datasets_v2       # Use different directory")
        print("  python evaluate.py datasets_v2 --judge # Different dir with judge")
        print("\nTag-based filtering (new flat structure):")
        print("  python evaluate.py datasets_flat     # Use flat structure")
        print("  python evaluate.py --tags 'rule:AIK_AI_no_comments'  # Filter by rule")
        print("  python evaluate.py --tags 'complexity:basic,category:real-world-case'  # Multiple tags")
        print("  python evaluate.py --tags 'language:javascript,source:team-feedback'   # More filters")
        print(
            "\nDefault mode is simple evaluation (fast). Use --judge for detailed analysis."
        )
        print("\nTest types:")
        print("  - rule-test: Tests that validate rule logic (default)")
        print(
            "  - system-test: Tests that validate system behavior (like unchanged violations)"
        )
        print("  - multi-rule: Tests that validate multiple rules on real PR scenarios")
        print("\nMulti-rule tests:")
        print("  - Place multi-rule test YAML files in datasets/multi-rule/ directory")
        print("  - All tests now use 'expected_rules' dict format (rule_name: boolean)")
        print("  - Tests multiple rules simultaneously on real PR scenarios")
        print("\nAvailable rules:")
        for rule in ALL_RULE_IDS:
            print(f"  - {rule}")
        sys.exit(0)

    # Parse arguments
    args = parse_command_line_args()
    run_evaluation(
        args["datasets_dir"],
        args["use_judge"],
        args["rule_filter"],
        args["test_type_filter"],
        args["tag_filter"],
        args["max_workers"],
    )
