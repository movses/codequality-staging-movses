#!/usr/bin/env python3
"""Export evaluation results to markdown format for PR comments."""

import json
import sys
from pathlib import Path
from datetime import datetime


def find_latest_result():
    """Find the most recent evaluation result file."""
    results_dir = Path("eval_results")
    if not results_dir.exists():
        return None

    json_files = list(results_dir.glob("evaluation_*.json"))
    if not json_files:
        return None

    # Sort by modification time, most recent first
    latest_file = max(json_files, key=lambda f: f.stat().st_mtime)
    return latest_file


def load_result(file_path):
    """Load evaluation result from JSON file."""
    try:
        with open(file_path, "r") as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ Error loading {file_path}: {e}", file=sys.stderr)
        return None


def get_status_emoji(accuracy):
    """Get status emoji based on accuracy."""
    if accuracy >= 0.8:
        return "🟢"
    elif accuracy >= 0.6:
        return "🟡"
    else:
        return "🔴"


def format_rule_name(rule_id):
    """Format rule ID to readable name."""
    return rule_id.replace("AIK_AI_", "").replace("_", " ").title()


def get_rule_id_display(rule_id):
    """Get the rule ID for display (keeping the full ID)."""
    return rule_id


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

        rule_id_display = get_rule_id_display(rule_id)
        status = get_status_emoji(rule_data["accuracy"])
        accuracy_pct = rule_data["accuracy"] * 100
        tests_str = f"{rule_data['passed']}/{rule_data['total_tests']}"

        output.append(
            f"| `{rule_id_display}` | {status} | {accuracy_pct:.1f}% | {tests_str} |"
        )

    # Top Performers
    rules_with_tests = [
        (rid, rd) for rid, rd in rule_accuracy.items() if rd["total_tests"] > 0
    ]
    if rules_with_tests:
        sorted_by_accuracy = sorted(
            rules_with_tests, key=lambda x: x[1]["accuracy"], reverse=True
        )

        output.append("\n### 🏆 Top Performers")
        for i, (rule_id, rule_data) in enumerate(sorted_by_accuracy[:3], 1):
            rule_id_display = get_rule_id_display(rule_id)
            accuracy_pct = rule_data["accuracy"] * 100
            tests = rule_data["total_tests"]
            output.append(
                f"{i}. **{rule_id_display}** - {accuracy_pct:.1f}% ({tests} tests)"
            )

        # Needs Attention (if more than 3 rules and some have low accuracy)
        low_performers = [r for r in sorted_by_accuracy if r[1]["accuracy"] < 0.8]
        if len(sorted_by_accuracy) > 3 and low_performers:
            output.append("\n### 🎯 Needs Attention")
            for rule_id, rule_data in low_performers[-3:]:
                rule_id_display = get_rule_id_display(rule_id)
                accuracy_pct = rule_data["accuracy"] * 100
                tests_str = f"{rule_data['passed']}/{rule_data['total_tests']}"
                output.append(
                    f"- **{rule_id_display}** - {accuracy_pct:.1f}% ({tests_str} passed)"
                )

    # Failed Tests Details
    failed_tests = []
    for rule_id, rule_data in rule_accuracy.items():
        for test in rule_data.get("test_details", []):
            if test["status"] == "FAIL":
                failed_tests.append((rule_id, test))

    if failed_tests:
        output.append("\n<details>")
        output.append(f"<summary>❌ Failed Tests ({len(failed_tests)})</summary>\n")

        for rule_id, test in failed_tests:
            rule_id_display = get_rule_id_display(rule_id)
            test_name = test["test_name"]
            file_name = test.get("file_name", "")

            output.append(f"**{rule_id_display} - {test_name}**")
            if file_name:
                output.append(f"- File: {file_name}")
            output.append("")

        output.append("</details>")

    # Footer
    output.append("\n---")
    output.append("*Generated by Code Quality Evaluation Bot*")

    return "\n".join(output)


def main():
    """Main function to export evaluation results as markdown."""
    # Find latest result
    latest_file = find_latest_result()

    if not latest_file:
        print(
            "❌ No evaluation results found in eval_results/ directory", file=sys.stderr
        )
        sys.exit(1)

    # Load result data
    data = load_result(latest_file)
    if not data:
        sys.exit(1)

    # Export as markdown
    markdown = export_markdown(data)
    print(markdown)


if __name__ == "__main__":
    main()
