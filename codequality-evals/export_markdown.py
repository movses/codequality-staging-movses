#!/usr/bin/env python3
"""Export evaluation results to markdown format for PR comments."""

import json
import sys
from pathlib import Path
from datetime import datetime

# Import consolidated utilities
from lib.file_utils import find_latest_result_file, load_json_file
from lib.eval_utils import get_rule_display_id, get_status_emoji_by_accuracy


# Using lib utilities instead of duplicate functions


def export_markdown(data):
    """Export evaluation results as markdown."""
    output = []

    # Header
    output.append("## 🤖 Code Quality Evaluation Results\n")

    # Extract data based on format
    if "metadata" in data:
        # New format
        metadata = data["metadata"]
        summary = data["summary"]
        rule_accuracy = data["rule_accuracy"]

        accuracy = summary["overall_accuracy"]
        total = summary["total_tests"]
        passed = summary["passed_tests"]
        failed = summary["failed_tests"]
        exec_time = metadata["execution_time_seconds"]
    else:
        # Old format
        summary = data["summary"]
        rule_accuracy = {}
        results = data.get("results", [])

        # Build rule accuracy from results
        for result in results:
            rule_id = result["rule_id"]
            if rule_id not in rule_accuracy:
                rule_accuracy[rule_id] = {
                    "total_tests": 0,
                    "passed": 0,
                    "failed": 0,
                    "accuracy": 0,
                    "test_details": [],
                }

            rule_accuracy[rule_id]["total_tests"] += 1
            if result["correct"]:
                rule_accuracy[rule_id]["passed"] += 1
            else:
                rule_accuracy[rule_id]["failed"] += 1

            # Add test details
            rule_accuracy[rule_id]["test_details"].append(
                {
                    "test_name": result["test_name"],
                    "file_name": result.get("file_name", ""),
                    "status": "PASS" if result["correct"] else "FAIL",
                }
            )

        # Calculate accuracy for each rule
        for rule_data in rule_accuracy.values():
            total_tests = rule_data["total_tests"]
            passed_tests = rule_data["passed"]
            rule_data["accuracy"] = passed_tests / total_tests if total_tests > 0 else 0

        accuracy = summary.get("success_rate", 0)
        total = summary["total_tests"]
        passed = summary["passed"]
        failed = summary["failed"]
        exec_time = summary.get("elapsed_time", 0)

    # Summary
    output.append(
        f"**Overall Accuracy:** {accuracy:.1%} ({passed}/{total} tests passed)  "
    )
    output.append(f"**Execution Time:** {exec_time:.1f}s\n")

    # Rule Performance Table
    output.append("### 📊 Rule Performance\n")
    output.append("| Rule | Status | Accuracy | Tests |")
    output.append("|------|--------|----------|-------|")

    # Sort rules by accuracy (best first)
    sorted_rules = sorted(
        rule_accuracy.items(), key=lambda x: (-x[1]["accuracy"], x[0])
    )

    for rule_id, rule_data in sorted_rules:
        if rule_data["total_tests"] == 0:
            continue

        rule_id_display = get_rule_display_id(rule_id)
        status = get_status_emoji_by_accuracy(rule_data["accuracy"])
        accuracy_pct = rule_data["accuracy"] * 100
        tests_str = f"{rule_data['passed']}/{rule_data['total_tests']}"

        output.append(
            f"| `{rule_id_display}` | {status} | {accuracy_pct:.1f}% | {tests_str} |"
        )

    # Top Performers and Needs Attention sections removed - no longer needed

    # Failed Tests Details
    failed_tests = []
    for rule_id, rule_data in rule_accuracy.items():
        for test in rule_data.get("test_details", []):
            if test["status"] == "FAIL":
                failed_tests.append((rule_id, test))

    if failed_tests:
        output.append("\n<details>")
        output.append(f"<summary>❌ Failed Tests ({len(failed_tests)})</summary>")
        output.append("")
        
        # Group failed tests by rule for better organization
        failed_by_rule = {}
        for rule_id, test in failed_tests:
            if rule_id not in failed_by_rule:
                failed_by_rule[rule_id] = []
            failed_by_rule[rule_id].append(test)
        
        # Display failed tests grouped by rule with proper markdown formatting
        for rule_id, tests in failed_by_rule.items():
            rule_id_display = get_rule_display_id(rule_id)
            output.append(f"#### 🔴 {rule_id_display}")
            output.append("")
            
            for test in tests:
                test_name = test["test_name"]
                file_name = test.get("file_name", "")

                output.append(f"  - *Sample name:* `{test_name}`")
                if file_name:
                    output.append(f"  - *File:* `{file_name}`")
                output.append("")
        
        output.append("</details>")

    # Footer
    output.append("\n---")
    output.append("*Generated by Code Quality Evaluation Bot*")

    return "\n".join(output)


def main():
    """Main function to export evaluation results as markdown."""
    # Find latest result
    latest_file = find_latest_result_file()

    if not latest_file:
        print(
            "❌ No evaluation results found in eval_results/ directory", file=sys.stderr
        )
        sys.exit(1)

    # Load result data
    data = load_json_file(latest_file)
    if not data:
        sys.exit(1)

    # Export as markdown
    markdown = export_markdown(data)
    print(markdown)


if __name__ == "__main__":
    main()
