#!/usr/bin/env python3
"""Main entry point for PR evaluation system."""

import sys
import os
import argparse
import json
from typing import List, Dict, Any, Optional
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import defaultdict

# Add parent and src directories to path to import codequality modules
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / "src"))

try:
    from codequality.pr_analysis import analyze_pr
    from codequality.rules import get_rules
    from fileBlacklists import is_blacklisted_for_codequality
except ImportError as e:
    print(f"Error: Could not import required modules: {e}")
    print("Make sure you're running from the project root directory.")
    print(f"Current working directory: {os.getcwd()}")
    print(f"Project root: {project_root}")
    sys.exit(1)

from gh_utils import (
    validate_environment, get_pr_info, get_file_at_commit, 
    GitHubCliError
)


def get_available_rules() -> List[str]:
    """Get list of available rule IDs."""
    try:
        rules = get_rules()
        return list(rules.keys())
    except Exception as e:
        print(f"Warning: Could not load rules: {e}")
        return []


def analyze_single_file(file_info: Dict[str, Any], pr_info: Dict[str, Any], rule_ids: List[str], index: int, total: int) -> Optional[Dict[str, Any]]:
    """Analyze a single file for concurrent processing."""
    file_path = file_info['path']
    status = file_info.get('status', 'modified')
    owner = pr_info['owner']
    repo = pr_info['repo']
    base_sha = pr_info['baseRefOid']
    head_sha = pr_info['headRefOid']
    
    print(f"[{index}/{total}] Processing {file_path} ({status})")
    
    # Skip files that are blacklisted for code quality
    if is_blacklisted_for_codequality(file_path):
        print(f"  → Skipping (blacklisted file)")
        return None
    
    # Get file contents
    old_content = ""
    new_content = ""
    
    try:
        if status != 'added':
            old_content = get_file_at_commit(owner, repo, file_path, base_sha)
        
        if status != 'removed':
            new_content = get_file_at_commit(owner, repo, file_path, head_sha)
    except Exception as e:
        print(f"  → Error fetching file content: {e}")
        return None
    
    # Skip if both contents are empty
    if not old_content and not new_content:
        print(f"  → Skipping (could not fetch file contents)")
        return None
    
    # Check file size limit
    max_size = 50 * 1024  # 50KB
    if len(old_content) > max_size or len(new_content) > max_size:
        print(f"  → Skipping (file too large: {max(len(old_content), len(new_content))} bytes)")
        return None
    
    try:
        # Run analysis
        findings = analyze_pr(file_path, old_content, new_content, rule_ids)
        
        if findings:
            print(f"  → Found {len(findings)} issues")
            return {
                'file_path': file_path,
                'status': status,
                'findings': findings,
                'old_size': len(old_content),
                'new_size': len(new_content)
            }
        else:
            print(f"  → No issues found")
            return None
            
    except Exception as e:
        print(f"  → Error analyzing file: {e}")
        return None


def analyze_pr_files(pr_info: Dict[str, Any], rule_ids: List[str], max_workers: int = 5) -> List[Dict[str, Any]]:
    """Analyze all changed files in a PR using concurrent processing.
    
    Args:
        pr_info: PR information from GitHub API
        rule_ids: List of rule IDs to run
        max_workers: Number of concurrent workers
        
    Returns:
        List of analysis results for each file
    """
    files = pr_info.get('files', [])
    total_files = len(files)
    
    print(f"Analyzing {total_files} changed files with {max_workers} workers...")
    
    results = []
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Submit all file analysis tasks
        future_to_index = {
            executor.submit(analyze_single_file, file_info, pr_info, rule_ids, i, total_files): i
            for i, file_info in enumerate(files, 1)
        }
        
        # Collect results as they complete
        for future in as_completed(future_to_index):
            try:
                result = future.result()
                if result:  # Only add non-None results
                    results.append(result)
            except Exception as e:
                index = future_to_index[future]
                print(f"  → Error in worker {index}: {e}")
    
    return results


def generate_rule_summary(results: List[Dict[str, Any]]) -> str:
    """Generate a summary of which rules failed and their messages."""
    rule_failures = defaultdict(list)
    
    # Collect all findings by rule
    for result in results:
        for finding in result['findings']:
            # Debug: log the finding structure
            print(f"DEBUG: Finding structure: {finding}")
            
            rule_id = finding.get('rule_id', 'unknown')
            message = finding.get('message', 'No message')
            line = finding.get('startLine', '?')
            priority = finding.get('priority', 'N/A')
            confidence = finding.get('confidence', 'N/A')
            
            file_path = result['file_path']
            
            print(f"DEBUG: rule_id={rule_id}, priority={priority}, confidence={confidence}")
            
            rule_failures[rule_id].append({
                'file': file_path,
                'line': line,
                'message': message,
                'priority': priority,
                'confidence': confidence
            })
    
    if not rule_failures:
        return "\n✅ No rule violations found!"
    
    summary_lines = ["\n" + "="*80]
    summary_lines.append("📊 RULE FAILURE SUMMARY")
    summary_lines.append("="*80)
    
    # Sort rules by number of failures (most common first)
    sorted_rules = sorted(rule_failures.items(), key=lambda x: len(x[1]), reverse=True)
    
    for rule_id, failures in sorted_rules:
        summary_lines.append(f"\n🔴 {rule_id} ({len(failures)} violations)")
        
        # Group by unique message
        message_groups = defaultdict(list)
        for failure in failures:
            message_groups[failure['message']].append(failure)
        
        for message, occurrences in message_groups.items():
            summary_lines.append(f"  💬 \"{message}\"")
            if len(occurrences) <= 3:
                # Show all occurrences if 3 or fewer
                for occ in occurrences:
                    summary_lines.append(f"    → {occ['file']}:{occ['line']} (priority:{occ['priority']}, confidence:{occ['confidence']})")
            else:
                # Show first 3 and a count for the rest
                for occ in occurrences[:3]:
                    summary_lines.append(f"    → {occ['file']}:{occ['line']} (priority:{occ['priority']}, confidence:{occ['confidence']})")
                summary_lines.append(f"    → ... and {len(occurrences)-3} more")
    
    summary_lines.append("\n" + "="*80)
    return "\n".join(summary_lines)


def main():
    """Main entry point for PR evaluation."""
    parser = argparse.ArgumentParser(
        description='Evaluate code quality on GitHub pull requests',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s https://github.com/owner/repo/pull/123              # Analyze PR
  %(prog)s https://github.com/owner/repo/pull/123 --output results.json  # Save to JSON
  %(prog)s https://github.com/owner/repo/pull/123 --format json         # JSON output
  %(prog)s https://github.com/owner/repo/pull/123 --workers 10          # Use 10 workers
  %(prog)s --list-rules                                        # List available rules
        """
    )
    
    parser.add_argument(
        'pr_url',
        nargs='?',  # Make optional for --list-rules
        help='GitHub PR URL (e.g., https://github.com/owner/repo/pull/123)'
    )
    
    parser.add_argument(
        '--output',
        help='Output file path (default: stdout)'
    )
    
    parser.add_argument(
        '--format',
        choices=['terminal', 'json', 'markdown'],
        default='terminal',
        help='Output format (default: terminal)'
    )
    
    parser.add_argument(
        '--list-rules',
        action='store_true',
        help='List available rules and exit'
    )
    
    parser.add_argument(
        '--workers',
        type=int,
        default=5,
        help='Number of concurrent workers (default: 5)'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Verbose output'
    )
    
    args = parser.parse_args()
    
    # List rules if requested
    if args.list_rules:
        available_rules = get_available_rules()
        if available_rules:
            print("Available rules:")
            for rule_id in sorted(available_rules):
                print(f"  {rule_id}")
        else:
            print("No rules found")
        return 0
    
    # Check if PR URL is provided when not listing rules
    if not args.pr_url:
        parser.error("pr_url is required unless using --list-rules")
    
    # Validate it's a full GitHub URL
    if not args.pr_url.startswith('https://github.com/'):
        parser.error("Please provide a full GitHub PR URL (e.g., https://github.com/owner/repo/pull/123)")
    
    try:
        # Validate environment
        validate_environment()
        
        # Get all available rules
        rule_ids = get_available_rules()
        if not rule_ids:
            print("Error: No rules available")
            return 1
        
        print(f"Running {len(rule_ids)} rules on PR...")
        
        # Get PR information
        pr_info = get_pr_info(args.pr_url)
        
        print(f"✓ Found PR #{pr_info['number']}: {pr_info['title']}")
        print(f"✓ Author: {pr_info['author']['login']}")
        print(f"✓ State: {pr_info['state']}")
        print(f"✓ Files changed: {len(pr_info.get('files', []))}")
        
        # Analyze PR
        results = analyze_pr_files(pr_info, rule_ids, args.workers)
        
        # Generate output
        if args.format == 'json':
            output_data = {
                'pr_info': {
                    'number': pr_info['number'],
                    'title': pr_info['title'],
                    'author': pr_info['author']['login'],
                    'state': pr_info['state']
                },
                'rules_run': rule_ids,
                'results': results,
                'summary': {
                    'total_files_analyzed': len(results),
                    'total_issues': sum(len(r['findings']) for r in results)
                }
            }
            
            output_str = json.dumps(output_data, indent=2)
        else:
            # Terminal format
            output_lines = []
            output_lines.append(f"\n🔍 Code Quality Analysis Results")
            output_lines.append(f"PR #{pr_info['number']}: {pr_info['title']}")
            output_lines.append(f"Author: {pr_info['author']['login']}")
            output_lines.append("")
            
            total_issues = sum(len(r['findings']) for r in results)
            output_lines.append(f"📊 Summary:")
            output_lines.append(f"  Files analyzed: {len(results)}")
            output_lines.append(f"  Total issues: {total_issues}")
            output_lines.append("")
            
            if results:
                for result in results:
                    file_path = result['file_path']
                    findings = result['findings']
                    
                    if findings:
                        output_lines.append(f"📝 {file_path} ({len(findings)} issues)")
                        for finding in findings:
                            rule_id = finding.get('rule_id', 'unknown')
                            message = finding.get('message', 'No message')
                            line = finding.get('startLine', '?')
                            output_lines.append(f"  • Line {line}: [{rule_id}] {message}")
                        output_lines.append("")
            
            # Add rule summary at the end
            rule_summary = generate_rule_summary(results)
            output_lines.append(rule_summary)
            
            output_str = "\n".join(output_lines)
        
        # Output results
        if args.output:
            with open(args.output, 'w') as f:
                f.write(output_str)
            print(f"✓ Results saved to {args.output}")
        else:
            print(output_str)
        
        return 0
        
    except GitHubCliError as e:
        print(f"Error: {e}")
        return 1
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())