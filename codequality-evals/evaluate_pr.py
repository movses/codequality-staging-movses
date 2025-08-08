#!/usr/bin/env python3
"""Main entry point for PR evaluation system."""

import sys
import os
import argparse
import json
from typing import List, Dict, Any, Optional
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed, TimeoutError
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
    try:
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
        
        if status != 'added':
            old_content = get_file_at_commit(owner, repo, file_path, base_sha)
        
        if status != 'removed':
            new_content = get_file_at_commit(owner, repo, file_path, head_sha)
        
        # Skip if both contents are empty
        if not old_content and not new_content:
            print(f"  → Skipping (could not fetch file contents)")
            return None
        
        # Check file size limit
        max_size = 50 * 1024  # 50KB
        if len(old_content) > max_size or len(new_content) > max_size:
            print(f"  → Skipping (file too large: {max(len(old_content), len(new_content))} bytes)")
            return None
        
        # Run analysis
        findings = analyze_pr(file_path, old_content, new_content, rule_ids)
        
        if findings:
            print(f"  → Found {len(findings)} issues")
            
            # Log reasoning for each finding
            for finding in findings:
                rule_id = finding.get('rule_id', 'unknown')
                reasoning = finding.get('reasoning', 'No reasoning provided')
                message = finding.get('message', 'No message')
                line = finding.get('startLine', '?')
                confidence = finding.get('confidence', 'N/A')
                
                print(f"\n  📝 Rule: {rule_id} (Line {line}, Confidence: {confidence})")
                print(f"     Message: {message}")
                print(f"     Reasoning: {reasoning}")
                
                # Show LLM input context if requested
                import os
                if os.environ.get('VERBOSE_LLM_INPUT', '').lower() == 'true':
                    # Build the same code context the LLM sees
                    from src.codequality.prompt_builder import build_code_prompt
                    from src.codequality.pr_analysis import get_changed_lines, generate_diff
                    
                    changed_lines = get_changed_lines(old_content, new_content)
                    diff = generate_diff(old_content, new_content)
                    code_context = build_code_prompt(file_path, new_content, changed_lines, diff)
                    
                    print(f"\n  {'='*60}")
                    print(f"  🔍 LLM INPUT CONTEXT for {rule_id}")
                    print(f"  {'='*60}")
                    print(f"{code_context}")
                    print(f"  {'='*60}")
            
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
        print(f"  → Error in analyze_single_file: {e}")
        import traceback
        traceback.print_exc()
        return None


def analyze_pr_files(pr_info: Dict[str, Any], rule_ids: List[str], max_workers: int = 4) -> List[Dict[str, Any]]:
    """Analyze all changed files in a PR using concurrent processing.
    
    Args:
        pr_info: PR information from GitHub API
        rule_ids: List of rule IDs to run
        max_workers: Number of concurrent workers (default: 4)
        
    Returns:
        List of analysis results for each file
    """
    files = pr_info.get('files', [])
    total_files = len(files)
    
    print(f"Analyzing {total_files} changed files with {max_workers} workers...")
    
    results = []
    
    # Process files concurrently with proper error handling
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Submit all tasks
        future_to_file = {
            executor.submit(analyze_single_file, file_info, pr_info, rule_ids, i, total_files): (i, file_info)
            for i, file_info in enumerate(files, 1)
        }
        
        # Collect results as they complete
        for future in as_completed(future_to_file):
            file_index, file_info = future_to_file[future]
            try:
                result = future.result(timeout=60)  # 60 second timeout per file
                if result:  # Only add non-None results
                    results.append(result)
            except TimeoutError:
                print(f"  → Timeout processing file {file_index}: {file_info['path']}")
            except Exception as e:
                print(f"  → Error processing file {file_index}: {e}")
                import traceback
                traceback.print_exc()
    
    return results


def generate_rule_summary(results: List[Dict[str, Any]], show_reasoning: bool = False) -> str:
    """Generate a summary of which rules failed and their messages."""
    rule_failures = defaultdict(list)
    
    # Collect all findings by rule
    for result in results:
        for finding in result['findings']:
            rule_id = finding.get('rule_id', 'unknown')
            message = finding.get('message', 'No message')
            line = finding.get('startLine', '?')
            priority = finding.get('priority', 'N/A')
            confidence = finding.get('confidence', 'N/A')
            reasoning = finding.get('reasoning', None)
            
            file_path = result['file_path']
            
            rule_failures[rule_id].append({
                'file': file_path,
                'line': line,
                'message': message,
                'priority': priority,
                'confidence': confidence,
                'reasoning': reasoning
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
                    if show_reasoning and occ.get('reasoning'):
                        # Wrap reasoning text for readability
                        reasoning_lines = occ['reasoning'].split('\n')
                        for r_line in reasoning_lines:
                            summary_lines.append(f"       📖 {r_line.strip()}")
            else:
                # Show first 3 and a count for the rest
                for occ in occurrences[:3]:
                    summary_lines.append(f"    → {occ['file']}:{occ['line']} (priority:{occ['priority']}, confidence:{occ['confidence']})")
                    if show_reasoning and occ.get('reasoning'):
                        reasoning_lines = occ['reasoning'].split('\n')
                        for r_line in reasoning_lines:
                            summary_lines.append(f"       📖 {r_line.strip()}")
                summary_lines.append(f"    → ... and {len(occurrences)-3} more")
    
    summary_lines.append("\n" + "="*80)
    return "\n".join(summary_lines)


def main():
    """Main entry point for PR evaluation."""
    # Import llm_client at the start to track timing
    from codequality.llm import llm_client
    
    parser = argparse.ArgumentParser(
        description='Evaluate code quality on GitHub pull requests',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s https://github.com/owner/repo/pull/123              # Analyze PR
  %(prog)s https://github.com/owner/repo/pull/123 --output results.json  # Save to JSON
  %(prog)s https://github.com/owner/repo/pull/123 --format json         # JSON output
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
        default=4,
        help='Number of concurrent workers for file processing (default: 4)'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Verbose output'
    )
    
    parser.add_argument(
        '--show-reasoning', '-r',
        action='store_true',
        help='Show AI reasoning for each violation (verbose mode)'
    )
    
    parser.add_argument(
        '--show-llm-input', '-l',
        action='store_true',
        help='Show the exact code sent to LLM for each rule (very verbose)'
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
        # Set environment variable for verbose LLM input logging if requested
        import os
        if args.show_llm_input:
            os.environ['VERBOSE_LLM_INPUT'] = 'true'
            print("✓ Verbose LLM input logging enabled")
            print(f"✓ VERBOSE_LLM_INPUT is set to: {os.environ.get('VERBOSE_LLM_INPUT')}")
        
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
            rule_summary = generate_rule_summary(results, show_reasoning=args.show_reasoning)
            output_lines.append(rule_summary)
            
            output_str = "\n".join(output_lines)
        
        # Output results
        if args.output:
            with open(args.output, 'w') as f:
                f.write(output_str)
            print(f"✓ Results saved to {args.output}")
        else:
            print(output_str)
        
        # Print LLM timing statistics
        llm_client.print_timing_stats()
        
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