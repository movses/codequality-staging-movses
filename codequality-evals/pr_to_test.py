#!/usr/bin/env python3
"""
Simple CLI to create bug report test cases from PRs.
Usage: python pr_to_test.py <pr_spec> <file_path> [rule_id]
"""

import sys
import subprocess
import yaml
from pathlib import Path


def run_cmd(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout.strip()


def main():
    if len(sys.argv) < 2:
        print("Usage: python pr_to_test.py <pr_spec> [file_path] [rule_id]")
        print("Examples:")
        print(
            "  python pr_to_test.py aikido-core#12154                              # List files"
        )
        print(
            "  python pr_to_test.py aikido-core#12154 client/src/file.vue          # Show diff + test case"
        )
        print(
            "  python pr_to_test.py aikido-core#12154 client/src/file.vue rule_id  # Save test case"
        )
        sys.exit(1)

    pr_spec = sys.argv[1]
    file_path = sys.argv[2] if len(sys.argv) > 2 else None
    rule_id = sys.argv[3] if len(sys.argv) > 3 else None

    # Parse PR spec
    if "#" in pr_spec:
        repo, pr_num = pr_spec.split("#")
        repo_flag = f"AikidoSec/{repo}"
    else:
        repo_flag = "AikidoSec/lambda-sast"  # Default
        pr_num = pr_spec

    # If no file specified, list files in PR
    if not file_path:
        print(f"📁 Files changed in PR {pr_spec}:")
        files = run_cmd(f"gh --repo {repo_flag} pr diff {pr_num} --name-only")
        if files:
            for i, file in enumerate(files.split("\n"), 1):
                print(f"  {i}. {file}")
        else:
            print("  No files found")
        print(f"\nUsage: python pr_to_test.py {pr_spec} <file_path> [rule_id]")
        return

    print(f"Fetching PR {pr_spec} file {file_path}...")

    # Get PR info
    pr_info = run_cmd(
        f"gh --repo {repo_flag} pr view {pr_num} --json title,url,headRefName"
    )
    try:
        import json

        pr_data = json.loads(pr_info)
        title = pr_data.get("title", "No title")
        url = pr_data.get("url", "")
        branch = pr_data.get("headRefName", "main")
    except:
        title = "No title"
        url = ""
        branch = "main"

    # Get diff
    diff = run_cmd(f"gh --repo {repo_flag} pr diff {pr_num} -- {file_path}")

    # Get old file (base branch)
    old_content = run_cmd(
        f"gh api repos/{repo_flag}/contents/{file_path} | jq -r .content | base64 -d"
    )

    # Get new file (PR branch)
    new_content = run_cmd(
        f'gh api "repos/{repo_flag}/contents/{file_path}?ref={branch}" | jq -r .content | base64 -d'
    )

    # Determine language
    ext = Path(file_path).suffix.lstrip(".")
    lang_map = {
        "js": "javascript",
        "jsx": "javascript",
        "ts": "typescript",
        "tsx": "typescript",
        "py": "python",
        "java": "java",
        "cs": "csharp",
        "go": "go",
        "rb": "ruby",
        "php": "php",
        "vue": "vue",
    }
    language = lang_map.get(ext, "generic")

    # Create test case
    test_case = {
        "name": f"Bug Report PR {pr_spec}",
        "description": title,
        # Usually false for bug report (testing that fix works)
        "should_trigger": False,
        "language": language,
        "notes": f"From {url} - File: {file_path}",
        "old_code": old_content,
        "new_code": new_content,
    }

    # Output
    print("\n" + "=" * 60)
    print("DIFF:")
    print("=" * 60)
    print(diff)

    print("\n" + "=" * 60)
    print("TEST CASE YAML:")
    print("=" * 60)
    print(yaml.dump(test_case, default_flow_style=False, sort_keys=False))

    # Save to file
    if rule_id:
        output_file = f"datasets/{rule_id}/bug-report-pr-{pr_num}.yaml"
        Path(f"datasets/{rule_id}").mkdir(exist_ok=True)
        with open(output_file, "w") as f:
            yaml.dump(test_case, f, default_flow_style=False, sort_keys=False)
        print(f"\n💾 Saved to: {output_file}")


if __name__ == "__main__":
    main()
