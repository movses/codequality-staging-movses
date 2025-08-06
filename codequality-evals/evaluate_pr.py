#!/usr/bin/env python3
"""Main entry point for PR evaluation system."""

import sys
import os
import argparse
import json
from typing import List, Dict, Any, Optional
from pathlib import Path

# Add parent and src directories to path to import codequality modules
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / "src"))

try:
    from codequality.pr_analysis import analyze_pr
    from codequality.rules import get_rules
except ImportError as e:
    print(f"Error: Could not import codequality modules: {e}")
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


def should_analyze_file(file_path: str) -> bool:
    """Check if file should be analyzed based on extension and size."""
    # Skip common binary and non-code files
    skip_extensions = {
        '.jpg', '.jpeg', '.png', '.gif', '.svg', '.ico',
        '.pdf', '.zip', '.tar', '.gz', '.bz2',
        '.exe', '.dll', '.so', '.dylib',
        '.mp4', '.avi', '.mov', '.mp3', '.wav'
    }
    
    file_ext = Path(file_path).suffix.lower()
    if file_ext in skip_extensions:
        return False
    
    # Focus on common code file extensions
    code_extensions = {
        '.py', '.js', '.ts', '.tsx', '.jsx', '.java', '.cpp', '.c', '.h',
        '.cs', '.go', '.rs', '.php', '.rb', '.scala', '.kt', '.swift',
        '.yaml', '.yml', '.json', '.xml', '.html', '.css', '.scss',
        '.sh', '.bash', '.ps1', '.sql'
    }
    
    # If it has a code extension, analyze it
    if file_ext in code_extensions:
        return True
    
    # If no extension, check if it looks like a code file
    if not file_ext:
        filename = Path(file_path).name.lower()
        code_files = {'dockerfile', 'makefile', 'rakefile', 'gemfile'}
        return filename in code_files
    
    return False


def analyze_pr_files(pr_info: Dict[str, Any], rule_ids: List[str]) -> List[Dict[str, Any]]:
    """Analyze all changed files in a PR.
    
    Args:
        pr_info: PR information from GitHub API
        rule_ids: List of rule IDs to run
        
    Returns:
        List of analysis results for each file
    """
    owner = pr_info['owner']
    repo = pr_info['repo']
    base_sha = pr_info['baseRefOid']
    head_sha = pr_info['headRefOid']
    files = pr_info.get('files', [])
    
    results = []
    total_files = len(files)
    
    print(f"Analyzing {total_files} changed files...")
    
    for i, file_info in enumerate(files, 1):
        file_path = file_info['path']
        status = file_info.get('status', 'modified')
        
        print(f"[{i}/{total_files}] Processing {file_path} ({status})")
        
        # Skip files that shouldn't be analyzed
        if not should_analyze_file(file_path):
            print(f"  → Skipping (unsupported file type)")
            continue
        
        # Get file contents
        old_content = ""
        new_content = ""
        
        if status != 'added':
            old_content = get_file_at_commit(owner, repo, file_path, base_sha)
        
        if status != 'removed':
            new_content = get_file_at_commit(owner, repo, file_path, head_sha)
        
        # Skip if both contents are empty
        if not old_content and not new_content:
            print(f"  → Skipping (could not fetch file contents)")
            continue
        
        # Check file size limit (50KB as mentioned in plan)
        max_size = 50 * 1024  # 50KB
        if len(old_content) > max_size or len(new_content) > max_size:
            print(f"  → Skipping (file too large: {max(len(old_content), len(new_content))} bytes)")
            continue
        
        try:
            # Run analysis
            findings = analyze_pr(file_path, old_content, new_content, rule_ids)
            
            if findings:
                print(f"  → Found {len(findings)} issues")
                results.append({
                    'file_path': file_path,
                    'status': status,
                    'findings': findings,
                    'old_size': len(old_content),
                    'new_size': len(new_content)
                })
            else:
                print(f"  → No issues found")
            
        except Exception as e:
            print(f"  → Error analyzing file: {e}")
            continue
    
    return results


def main():
    """Main entry point for PR evaluation."""
    parser = argparse.ArgumentParser(
        description='Evaluate code quality on GitHub pull requests',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s 990                    # Analyze PR #990 in current repo
  %(prog)s https://github.com/owner/repo/pull/123  # Analyze PR from URL
  %(prog)s 990 --rules AIK_AI_long_function        # Run specific rules only
  %(prog)s 990 --output results.json              # Save results to JSON
        """
    )
    
    parser.add_argument(
        'pr_identifier',
        nargs='?',
        help='PR number (e.g., 990) or GitHub PR URL'
    )
    
    parser.add_argument(
        '--rules',
        nargs='*',
        help='Specific rule IDs to run (default: all rules)'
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
    
    # Check if PR identifier is provided when not listing rules
    if not args.pr_identifier:
        parser.error("pr_identifier is required unless using --list-rules")
    
    try:
        # Validate environment
        validate_environment()
        
        # Get available rules
        available_rules = get_available_rules()
        if not available_rules:
            print("Error: No rules available")
            return 1
        
        # Determine which rules to run
        if args.rules:
            rule_ids = []
            for rule_id in args.rules:
                if rule_id in available_rules:
                    rule_ids.append(rule_id)
                else:
                    print(f"Warning: Rule '{rule_id}' not found")
            if not rule_ids:
                print("Error: No valid rules specified")
                return 1
        else:
            rule_ids = available_rules
        
        print(f"Running {len(rule_ids)} rules on PR...")
        
        # Get PR information
        pr_info = get_pr_info(args.pr_identifier)
        
        print(f"✓ Found PR #{pr_info['number']}: {pr_info['title']}")
        print(f"✓ Author: {pr_info['author']['login']}")
        print(f"✓ State: {pr_info['state']}")
        print(f"✓ Files changed: {len(pr_info.get('files', []))}")
        
        # Analyze PR
        results = analyze_pr_files(pr_info, rule_ids)
        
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
                            line = finding.get('line', '?')
                            output_lines.append(f"  • Line {line}: [{rule_id}] {message}")
                        output_lines.append("")
            
            if total_issues == 0:
                output_lines.append("✅ No issues found!")
            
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