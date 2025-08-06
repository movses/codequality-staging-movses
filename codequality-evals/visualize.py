#!/usr/bin/env python3
"""Terminal UI to visualize recent evaluation results."""

import json
import os
import sys
import yaml
from pathlib import Path
from datetime import datetime


def get_all_rule_ids_from_datasets(datasets_dir="datasets_flat"):
    """Discover all rule IDs from the datasets directory."""
    rule_ids = set()
    datasets_path = Path(datasets_dir)

    if not datasets_path.exists():
        return []

    # For flat structure, look in rules subdirectory
    rules_dir = datasets_path / "rules"
    if rules_dir.exists():
        for rule_dir in rules_dir.iterdir():
            if rule_dir.is_dir() and rule_dir.name.startswith("AIK_AI_"):
                rule_ids.add(rule_dir.name)

    # Also scan YAML files to find rules in use
    for yaml_file in datasets_path.rglob("*.yaml"):
        try:
            with open(yaml_file, "r") as f:
                content = yaml.safe_load(f)
                if content and "rules" in content:
                    for rule in content["rules"]:
                        if isinstance(rule, str) and rule.startswith("AIK_AI_"):
                            rule_ids.add(rule)
        except:
            pass

    return sorted(list(rule_ids))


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
        print(f"❌ Error loading {file_path}: {e}")
        return None


def print_header(title, width=80):
    """Print a formatted header."""
    print("=" * width)
    print(f"{title:^{width}}")
    print("=" * width)


def print_summary(data):
    """Print evaluation summary."""
    # Handle both old and new JSON formats
    if "metadata" in data:
        # New format
        metadata = data["metadata"]
        summary = data["summary"]

        print(f"📅 Evaluation Date: {metadata['evaluation_date']}")
        print(f"⏱️  Execution Time: {metadata['execution_time_seconds']:.1f}s")
        print(f"📂 Dataset: {metadata['dataset_directory']}")
        print()

        accuracy = summary["overall_accuracy"]
        total = summary["total_tests"]
        passed = summary["passed_tests"]
        failed = summary["failed_tests"]
    else:
        # Old format
        summary = data["summary"]

        # Convert timestamp to readable date if available
        timestamp = data.get("timestamp", data.get("evaluation_timestamp"))
        if timestamp:
            date_str = datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S")
            print(f"📅 Evaluation Date: {date_str}")

        elapsed = summary.get("elapsed_time", 0)
        print(f"⏱️  Execution Time: {elapsed:.1f}s")
        print()

        accuracy = summary.get("success_rate", 0)
        total = summary["total_tests"]
        passed = summary["passed"]
        failed = summary["failed"]

    print("📊 OVERALL RESULTS:")
    print(f"   Total Tests: {total}")
    print(f"   ✅ Passed: {passed}")
    print(f"   ❌ Failed: {failed}")
    print(f"   🎯 Accuracy: {accuracy:.1%}")


def create_bar_chart(value, max_value, width=40):
    """Create a simple ASCII bar chart."""
    if max_value == 0:
        return "█" * 0 + "░" * width

    filled = int((value / max_value) * width)
    return "█" * filled + "░" * (width - filled)


def print_rule_breakdown(data):
    """Print per-rule accuracy breakdown with visual bars."""
    # Handle both old and new JSON formats
    if "rule_accuracy" in data:
        # New format
        rule_accuracy = data["rule_accuracy"]

        # Handle renamed rules (fail_fast -> prefer_early_return)
        if (
            "AIK_AI_fail_fast" in rule_accuracy
            and "AIK_AI_prefer_early_return" not in rule_accuracy
        ):
            rule_accuracy["AIK_AI_prefer_early_return"] = rule_accuracy.pop(
                "AIK_AI_fail_fast"
            )
    else:
        # Old format - build rule accuracy from results
        rule_accuracy = {}
        results = data.get("results", [])

        # Build rule accuracy from detailed results
        for result in results:
            rule_id = result["rule_id"]
            # Handle renamed rules
            if rule_id == "AIK_AI_fail_fast":
                rule_id = "AIK_AI_prefer_early_return"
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

            # Calculate accuracy
            total = rule_accuracy[rule_id]["total_tests"]
            passed = rule_accuracy[rule_id]["passed"]
            rule_accuracy[rule_id]["accuracy"] = passed / total if total > 0 else 0

    # Get all available rules from datasets directory
    dataset_path = data.get("metadata", {}).get("dataset_directory", "datasets")
    all_available_rules = get_all_rule_ids_from_datasets(dataset_path)

    # Add missing rules with zero tests
    for rule_id in all_available_rules:
        if rule_id not in rule_accuracy:
            rule_accuracy[rule_id] = {
                "total_tests": 0,
                "passed": 0,
                "failed": 0,
                "accuracy": 0,
                "test_details": [],
            }

    if not rule_accuracy:
        print("\n📋 No rule accuracy data available")
        return

    # Count rules with and without tests
    rules_with_tests = len([r for r in rule_accuracy.values() if r["total_tests"] > 0])
    total_available_rules = len(rule_accuracy)

    # Also check for rules in detailed_results that might not be in rule_accuracy
    if "detailed_results" in data:
        for result in data["detailed_results"]:
            rule_id = result.get("rule_id", "")
            if rule_id and rule_id not in rule_accuracy:
                # Add missing rule from detailed results
                rule_accuracy[rule_id] = {
                    "total_tests": 0,
                    "passed": 0,
                    "failed": 0,
                    "accuracy": 0,
                    "test_details": [],
                }

        # Rebuild rule accuracy from detailed results if needed
        for result in data["detailed_results"]:
            rule_id = result.get("rule_id", "")
            if rule_id and rule_id not in rule_accuracy:
                rule_accuracy[rule_id] = {
                    "total_tests": 0,
                    "passed": 0,
                    "failed": 0,
                    "accuracy": 0,
                    "test_details": [],
                }

            if rule_id in rule_accuracy:
                # Check if this test is already counted
                test_name = result.get("test_name", "")
                already_counted = any(
                    t.get("test_name") == test_name
                    for t in rule_accuracy[rule_id].get("test_details", [])
                )

                if not already_counted:
                    rule_accuracy[rule_id]["total_tests"] += 1
                    if result.get("correct", False):
                        rule_accuracy[rule_id]["passed"] += 1
                    else:
                        rule_accuracy[rule_id]["failed"] += 1

                    # Recalculate accuracy
                    total = rule_accuracy[rule_id]["total_tests"]
                    passed = rule_accuracy[rule_id]["passed"]
                    rule_accuracy[rule_id]["accuracy"] = (
                        passed / total if total > 0 else 0
                    )

    # Recount after potential additions
    rules_with_tests = len([r for r in rule_accuracy.values() if r["total_tests"] > 0])
    total_available_rules = len(rule_accuracy)

    print(
        f"\n📋 RULE ACCURACY BREAKDOWN ({rules_with_tests}/{total_available_rules} rules tested):"
    )
    print("-" * 90)

    # Find max total tests for scaling bars
    max_tests = max(
        (rule_data["total_tests"] for rule_data in rule_accuracy.values()), default=1
    )

    # Sort rules by accuracy (worst first for attention)
    sorted_rules = sorted(rule_accuracy.items(), key=lambda x: x[1]["accuracy"])

    for rule_id, rule_data in sorted_rules:
        total = rule_data["total_tests"]
        passed = rule_data["passed"]
        failed = rule_data["failed"]
        accuracy = rule_data["accuracy"]

        # Create visual bar
        bar = create_bar_chart(passed, total, 20)

        # Color coding
        if total == 0:
            status = "⚪"  # White/gray for no tests
        elif accuracy >= 0.8:
            status = "🟢"  # Green
        elif accuracy >= 0.6:
            status = "🟡"  # Yellow
        else:
            status = "🔴"  # Red

        # Format rule name (truncate if too long)
        rule_name = rule_id.replace("AIK_AI_", "").replace("_", " ").title()
        if len(rule_name) > 25:
            rule_name = rule_name[:22] + "..."

        if total == 0:
            print(f"{status} {rule_name:<25} [{bar}] {passed:>2}/{total:<2} (no tests)")
        else:
            print(
                f"{status} {rule_name:<25} [{bar}] {passed:>2}/{total:<2} ({accuracy:>5.1%})"
            )


def print_failed_tests(data):
    """Print details of failed tests."""
    failed_tests = []

    # Handle both old and new JSON formats
    if "rule_accuracy" in data:
        # New format
        rule_accuracy = data["rule_accuracy"]
        for rule_id, rule_data in rule_accuracy.items():
            # Handle renamed rules
            display_rule_id = (
                "AIK_AI_prefer_early_return"
                if rule_id == "AIK_AI_fail_fast"
                else rule_id
            )
            for test in rule_data.get("test_details", []):
                if test["status"] == "FAIL":
                    failed_tests.append((display_rule_id, test))

    # Also check detailed_results which might have failures not in rule_accuracy
    if "detailed_results" in data:
        for result in data["detailed_results"]:
            if not result.get("correct", True):
                rule_id = result.get("rule_id", "")
                display_rule_id = (
                    "AIK_AI_prefer_early_return"
                    if rule_id == "AIK_AI_fail_fast"
                    else rule_id
                )
                # Check if already added (by test_name AND file_name)
                test_name = result.get("test_name", "")
                file_name = result.get("file_name", "")
                already_added = any(
                    test[1].get("test_name") == test_name
                    and test[1].get("file_name") == file_name
                    for test in failed_tests
                )
                if not already_added:
                    failed_tests.append((display_rule_id, result))
    else:
        # Old format - get failed tests from results
        results = data.get("results", [])
        for result in results:
            if not result["correct"]:
                # Handle renamed rules
                rule_id = result["rule_id"]
                display_rule_id = (
                    "AIK_AI_prefer_early_return"
                    if rule_id == "AIK_AI_fail_fast"
                    else rule_id
                )
                failed_tests.append((display_rule_id, result))

    if not failed_tests:
        print("\n🎉 All tests passed!")
        return

    print(f"\n❌ FAILED TESTS ({len(failed_tests)}):")
    print("-" * 90)

    for rule_id, test in failed_tests:
        # Handle multi-rule tests which have rule_id=None
        if rule_id is None:
            rule_name = "Multi-Rule Test"
        else:
            rule_name = rule_id.replace("AIK_AI_", "").replace("_", " ").title()
        
        test_name = test.get("test_name", "Unknown Test")
        file_name = test.get("file_name", "Unknown File")

        print(f"\n🔍 {rule_name} - {test_name}")
        print(f"   File: {file_name}")

        false_negatives = test.get("false_negatives", [])
        false_positives = test.get("false_positives", [])

        if false_negatives:
            print(f"   🚫 Missing rules: {', '.join(false_negatives)}")
        if false_positives:
            print(f"   ⚠️  Unexpected rules: {', '.join(false_positives)}")


def print_top_performers(data):
    """Print top and bottom performing rules."""
    # Handle both old and new JSON formats
    if "rule_accuracy" in data:
        # New format
        rule_accuracy = data["rule_accuracy"]
    else:
        # Old format - build from results
        rule_accuracy = {}
        results = data.get("results", [])

        for result in results:
            rule_id = result["rule_id"]
            # Handle renamed rules
            if rule_id == "AIK_AI_fail_fast":
                rule_id = "AIK_AI_prefer_early_return"
            if rule_id not in rule_accuracy:
                rule_accuracy[rule_id] = {"total_tests": 0, "passed": 0, "accuracy": 0}

            rule_accuracy[rule_id]["total_tests"] += 1
            if result["correct"]:
                rule_accuracy[rule_id]["passed"] += 1

            # Calculate accuracy
            total = rule_accuracy[rule_id]["total_tests"]
            passed = rule_accuracy[rule_id]["passed"]
            rule_accuracy[rule_id]["accuracy"] = passed / total if total > 0 else 0

    if not rule_accuracy:
        return

    rules_with_tests = [
        (rule_id, rule_data)
        for rule_id, rule_data in rule_accuracy.items()
        if rule_data["total_tests"] > 0
    ]

    if not rules_with_tests:
        return

    # Sort by accuracy
    sorted_by_accuracy = sorted(
        rules_with_tests, key=lambda x: x[1]["accuracy"], reverse=True
    )

    print("\n🏆 PERFORMANCE SUMMARY:")
    print("-" * 50)

    # Top performers
    top_3 = sorted_by_accuracy[:3]
    print("🥇 Best Performing Rules:")
    for i, (rule_id, rule_data) in enumerate(top_3, 1):
        rule_name = rule_id.replace("AIK_AI_", "").replace("_", " ").title()
        accuracy = rule_data["accuracy"]
        total = rule_data["total_tests"]
        print(f"   {i}. {rule_name:<30} {accuracy:>5.1%} ({total} tests)")

    # Bottom performers (if more than 3 rules)
    if len(sorted_by_accuracy) > 3:
        bottom_3 = sorted_by_accuracy[-3:]
        print("\n🎯 Needs Attention:")
        for rule_id, rule_data in bottom_3:
            rule_name = rule_id.replace("AIK_AI_", "").replace("_", " ").title()
            accuracy = rule_data["accuracy"]
            total = rule_data["total_tests"]
            print(f"   • {rule_name:<30} {accuracy:>5.1%} ({total} tests)")


def main():
    """Main function to display evaluation results."""
    # Check for help flag
    if len(sys.argv) > 1 and sys.argv[1] in ["-h", "--help"]:
        print("Usage: python visualize.py [evaluation_file.json]")
        print(
            "  evaluation_file.json: Optional path to a specific evaluation result file"
        )
        print("                       If not provided, displays the most recent result")
        print("\nExamples:")
        print("  python visualize.py                           # Show latest result")
        print("  python visualize.py evaluation_1753707115.json # Show specific result")
        print(
            "  python visualize.py eval_results/my_eval.json  # Show result with full path"
        )
        sys.exit(0)

    # Check if a specific file was provided
    if len(sys.argv) > 1:
        # Use the provided filename
        file_path = sys.argv[1]

        # If it's just a filename without path, look in eval_results/
        if not os.path.dirname(file_path):
            file_path = os.path.join("eval_results", file_path)

        if not os.path.exists(file_path):
            print(f"❌ File not found: {file_path}")
            sys.exit(1)

        latest_file = Path(file_path)
    else:
        # Find latest result
        latest_file = find_latest_result()

        if not latest_file:
            print("❌ No evaluation results found in eval_results/ directory")
            print("💡 Run './evaluate.py' first to generate results")
            sys.exit(1)

    # Load result data
    data = load_result(latest_file)
    if not data:
        sys.exit(1)

    # Clear screen (optional)
    if sys.stdout.isatty():
        os.system("clear" if os.name == "posix" else "cls")

    # Display results
    print_header("CODE QUALITY EVALUATION RESULTS")
    print_summary(data)
    print_rule_breakdown(data)
    print_top_performers(data)
    print_failed_tests(data)

    print("\n" + "=" * 80)
    print(f"📄 Full results: {latest_file}")
    print(f"🔄 Run './evaluate.py' to generate new results")
    print("=" * 80)


if __name__ == "__main__":
    main()
