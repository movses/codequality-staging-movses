#!/usr/bin/env python3
"""
PR Feedback - Interactive tool for adding PR feedback to evaluation dataset.

This tool allows you to:
1. Select PR comments using an interactive UI
2. Associate comments with specific rules  
3. Set ground truth (should trigger or not)
4. Export as YAML dataset files compatible with the evaluation system
5. Test rules immediately to verify behavior

Usage: ./pr_feedback.py <PR_URL>
"""

import json
import sys
import subprocess
from typing import List, Dict, Any, Optional, Tuple
from pathlib import Path
from datetime import datetime
import argparse
import textwrap
import yaml
import re

# Add parent and src directories to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / "src"))

from gh_utils import (
    validate_environment, get_pr_info, get_file_at_commit,
    GitHubCliError
)

# Import codequality modules directly
try:
    from codequality.rules import get_rules
except ImportError as e:
    print(f"Error: Could not import codequality modules: {e}")
    print("Make sure you're running from the project root directory.")
    sys.exit(1)

# Try to import UI libraries
try:
    import questionary
    from questionary import Choice
    from questionary import Style
    UI_AVAILABLE = True
    
    # Custom style for better visibility
    custom_style = Style([
        ('qmark', 'fg:#E91E63 bold'),
        ('question', 'bold'),
        ('answer', 'fg:#5F819D bold'),
        ('pointer', 'fg:#FF9D00 bold'),
        ('highlighted', 'fg:#FF9D00 bold'),
        ('selected', 'fg:#5F819D'),
        ('separator', 'fg:#6B6B6B'),
        ('instruction', 'fg:#808080'),
        ('text', ''),
    ])
except ImportError:
    UI_AVAILABLE = False
    print("Error: questionary is required for this tool")
    print("Install with: pip install questionary")
    sys.exit(1)


def get_available_rules() -> List[str]:
    """Get list of available rule IDs."""
    try:
        rules = get_rules()
        return list(rules.keys())
    except Exception as e:
        print(f"Warning: Could not load rules: {e}")
        return []


def get_pr_comments(owner: str, repo: str, pr_number: int) -> List[Dict[str, Any]]:
    """Fetch all comments from a PR using GitHub CLI."""
    try:
        # Get issue comments (general PR comments)
        cmd = ['gh', 'api', f'repos/{owner}/{repo}/issues/{pr_number}/comments',
               '--jq', '.[] | {id, body, user: .user.login, created_at, html_url}']
        
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        issue_comments = []
        if result.returncode == 0 and result.stdout.strip():
            for line in result.stdout.strip().split('\n'):
                if line:
                    issue_comments.append(json.loads(line))
        
        # Get review comments (inline code comments)
        cmd = ['gh', 'api', f'repos/{owner}/{repo}/pulls/{pr_number}/comments',
               '--jq', '.[] | {id, body, user: .user.login, path, line, original_line, created_at, html_url, diff_hunk}']
        
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        review_comments = []
        if result.returncode == 0 and result.stdout.strip():
            for line in result.stdout.strip().split('\n'):
                if line:
                    review_comments.append(json.loads(line))
        
        # Combine and format comments
        all_comments = []
        
        # Add issue comments
        for comment in issue_comments:
            all_comments.append({
                'type': 'issue',
                'id': comment['id'],
                'body': comment['body'],
                'author': comment['user'],
                'created_at': comment['created_at'],
                'url': comment['html_url']
            })
        
        # Add review comments
        for comment in review_comments:
            all_comments.append({
                'type': 'review',
                'id': comment['id'],
                'body': comment['body'],
                'author': comment['user'],
                'path': comment.get('path'),
                'line': comment.get('line') or comment.get('original_line'),
                'diff_hunk': comment.get('diff_hunk', ''),
                'created_at': comment['created_at'],
                'url': comment['html_url']
            })
        
        # Sort by creation time
        all_comments.sort(key=lambda x: x['created_at'])
        
        return all_comments
        
    except Exception as e:
        print(f"Error fetching comments: {e}")
        return []


def format_comment_for_display(comment: Dict[str, Any], index: int) -> str:
    """Format a comment for display in the picker."""
    parts = [f"#{index + 1}"]
    
    # Add author
    parts.append(f"[{comment['author']}]")
    
    # Add file/line info for review comments
    if comment['type'] == 'review' and comment.get('path'):
        parts.append(f"{comment['path']}")
        if comment.get('line'):
            parts.append(f"L{comment['line']}")
    
    # Add truncated body
    body = comment['body'].replace('\n', ' ').strip()
    if len(body) > 80:
        body = body[:80] + "..."
    parts.append(f"- {body}")
    
    return " ".join(parts)


def display_comment_details(comment: Dict[str, Any], pr_info: Dict[str, Any]) -> None:
    """Display detailed comment information including diff."""
    try:
        print("\n" + "="*80)
        print(f"Author: {comment.get('author', 'Unknown')} | Date: {comment.get('created_at', 'Unknown')[:10]}")
        
        if comment.get('type') == 'review' and comment.get('path'):
            print(f"File: {comment['path']}")
            if comment.get('line'):
                print(f"Line: {comment['line']}")
        
        print(f"\nComment:")
        body = comment.get('body', 'No comment body')
        wrapped = textwrap.fill(body, width=78, initial_indent="  ", subsequent_indent="  ")
        print(wrapped)
        
        # Show diff hunk if available
        diff_hunk = comment.get('diff_hunk')
        if diff_hunk and diff_hunk.strip():
            print(f"\nCode context:")
            print("-"*80)
            try:
                for line in diff_hunk.split('\n'):
                    if line.startswith('+'):
                        print(f"\033[32m{line}\033[0m")  # Green for additions
                    elif line.startswith('-'):
                        print(f"\033[31m{line}\033[0m")  # Red for deletions
                    elif line.startswith('@@'):
                        print(f"\033[36m{line}\033[0m")  # Cyan for line numbers
                    else:
                        print(line)
            except Exception as e:
                print(f"Error displaying diff: {e}")
                print(f"Raw diff: {diff_hunk}")
        elif comment.get('type') == 'review':
            print(f"\nNo diff context available for this comment")
        
        print("="*80)
    except Exception as e:
        print(f"Error in display_comment_details: {e}")
        print(f"Comment data: {comment}")
        import traceback
        traceback.print_exc()


def select_comments_ui(comments: List[Dict[str, Any]], pr_info: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Select multiple comments using UI picker."""
    if not comments:
        return []
    
    choices = []
    for i, comment in enumerate(comments):
        choice_text = format_comment_for_display(comment, i)
        choices.append(Choice(title=choice_text, value=i))
    
    selected_indices = questionary.checkbox(
        "Select comments to process:",
        choices=choices,
        style=custom_style,
        instruction="(↑/↓ to navigate, SPACE to select, ENTER to confirm)"
    ).ask()
    
    if selected_indices is None:
        return []
    
    # Show details of selected comments
    selected_comments = [comments[i] for i in selected_indices]
    if selected_comments:
        print(f"\n📋 Selected {len(selected_comments)} comment(s). Details:")
        try:
            for comment in selected_comments:
                display_comment_details(comment, pr_info)
        except Exception as e:
            print(f"Error displaying comment details: {e}")
            import traceback
            traceback.print_exc()
    
    return selected_comments


def select_rule_ui(available_rules: List[str], comment: Dict[str, Any], pr_info: Dict[str, Any]) -> Optional[str]:
    """Select a rule using UI picker with comment context."""
    # Display the comment details again for context
    print("\n" + "="*80)
    print("🔍 SELECTING RULE FOR THIS COMMENT:")
    display_comment_details(comment, pr_info)
    
    # Group rules by category
    rule_categories = {}
    for rule in sorted(available_rules):
        # Extract category from rule name (e.g., AIK_AI_deep_indentation -> deep_indentation)
        parts = rule.split('_')
        if len(parts) > 2:
            category = '_'.join(parts[2:])
        else:
            category = rule
        
        rule_categories[rule] = category
    
    # Sort rules by category
    sorted_rules = sorted(available_rules, key=lambda r: (rule_categories[r], r))
    
    # Create choices
    choices = []
    last_category = None
    for rule in sorted_rules:
        category = rule_categories[rule]
        
        # Add visual separator between categories
        if last_category and last_category != category:
            choices.append(Choice(title="─" * 40, value=None, disabled=True))
        
        choices.append(Choice(title=rule, value=rule))
        last_category = category
    
    selected = questionary.select(
        "Select the rule this comment relates to:",
        choices=choices,
        style=custom_style,
        use_shortcuts=False,  # Disable shortcuts since we have too many rules
        use_arrow_keys=True,
        instruction="(↑/↓ to navigate, type to search, ENTER to select)"
    ).ask()
    
    return selected


def get_ground_truth_ui(comment: Dict[str, Any], rule: str) -> Optional[Tuple[bool, str]]:
    """Get ground truth using UI picker."""
    print(f"\n📝 Rule: {rule}")
    print(f"💬 Comment: {comment['body'][:100]}...")
    
    choice = questionary.select(
        "What is the expected behavior?",
        choices=[
            Choice("✅ Rule SHOULD trigger (comment correctly identifies an issue)", value="should_trigger"),
            Choice("❌ Rule should NOT trigger (false positive)", value="false_positive"),
            Choice("🔧 Rule is missing (issue exists but rule doesn't detect it)", value="missing_rule")
        ],
        style=custom_style
    ).ask()
    
    if not choice:
        return None
    
    # Get reason with appropriate prompt
    if choice == "should_trigger":
        prompt = "Why should this rule trigger? Brief explanation:"
    elif choice == "false_positive":
        prompt = "Why is this a false positive? Brief explanation:"
    else:  # missing_rule
        prompt = "What should be detected that isn't? Brief explanation:"
    
    reason = questionary.text(
        prompt,
        validate=lambda text: len(text.strip()) > 0 or "Please provide a reason",
        style=custom_style
    ).ask()
    
    if not reason:
        return None
    
    if choice == "should_trigger":
        return True, reason
    elif choice == "false_positive":
        return False, reason
    else:  # missing_rule
        return True, f"MISSING_RULE: {reason}"


def get_file_context(pr_info: Dict[str, Any], comment: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Get file content context for a review comment."""
    if comment['type'] != 'review' or not comment.get('path'):
        return None
    
    owner = pr_info['owner']
    repo = pr_info['repo']
    file_path = comment['path']
    
    try:
        # Get file content at head commit
        head_content = get_file_at_commit(owner, repo, file_path, pr_info['headRefOid'])
        
        # Get file content at base commit
        base_content = get_file_at_commit(owner, repo, file_path, pr_info['baseRefOid'])
        
        return {
            'path': file_path,
            'line': comment.get('line'),
            'head_content': head_content,
            'base_content': base_content
        }
    except Exception as e:
        print(f"⚠️  Could not fetch file context: {e}")
        return None


def detect_language(file_path: str) -> str:
    """Detect programming language from file extension."""
    extension_map = {
        '.py': 'python',
        '.js': 'javascript', 
        '.ts': 'typescript',
        '.tsx': 'typescript',
        '.jsx': 'javascript',
        '.java': 'java',
        '.kt': 'kotlin',
        '.scala': 'scala',
        '.go': 'go',
        '.rs': 'rust',
        '.cpp': 'cpp',
        '.c': 'c',
        '.cs': 'csharp',
        '.php': 'php',
        '.rb': 'ruby',
        '.swift': 'swift',
        '.yml': 'yaml',
        '.yaml': 'yaml',
        '.json': 'json',
        '.xml': 'xml',
        '.html': 'html',
        '.css': 'css',
        '.scss': 'scss',
        '.sh': 'bash',
        '.sql': 'sql'
    }
    
    if not file_path:
        return 'text'
    
    ext = Path(file_path).suffix.lower()
    return extension_map.get(ext, 'text')


def save_evaluation_case(
    pr_info: Dict[str, Any],
    comment: Dict[str, Any],
    rule_id: str,
    should_trigger: bool,
    reason: str,
    file_context: Optional[Dict[str, Any]],
    output_dir: Path
) -> Path:
    """Save the evaluation case in YAML format matching the dataset structure."""
    # Create rule-specific directory
    rule_dir = output_dir / 'datasets' / rule_id
    rule_dir.mkdir(parents=True, exist_ok=True)
    
    # Find next sample number
    existing_samples = list(rule_dir.glob('sample-*.yaml'))
    if existing_samples:
        sample_numbers = []
        for sample_file in existing_samples:
            match = re.search(r'sample-(\d+)\.yaml', sample_file.name)
            if match:
                sample_numbers.append(int(match.group(1)))
        next_number = max(sample_numbers) + 1 if sample_numbers else 1
    else:
        next_number = 1
    
    # Detect language
    language = 'text'
    if file_context and file_context.get('path'):
        language = detect_language(file_context['path'])
    
    # Create dataset entry in the same format as existing samples
    case_data = {
        'name': rule_id,
        'description': f"{reason} (from PR #{pr_info['number']})",
        'should_trigger': should_trigger,
        'supported_languages': [language],
        'language': language,
        'old_code': file_context.get('base_content', '') if file_context else '',
        'new_code': file_context.get('head_content', '') if file_context else '',
        'notes': f"Generated from PR comment by {comment['author']}. Comment: {comment['body'][:100]}..."
    }
    
    # Generate filename
    filename = f"sample-{next_number}.yaml"
    filepath = rule_dir / filename
    
    # Save in YAML format
    with open(filepath, 'w') as f:
        yaml.dump(case_data, f, default_flow_style=False, sort_keys=False)
    
    # Also save metadata separately for reference
    metadata_dir = output_dir / 'metadata'
    metadata_dir.mkdir(parents=True, exist_ok=True)
    
    metadata = {
        'created_at': datetime.now().isoformat(),
        'pr_url': f"https://github.com/{pr_info['owner']}/{pr_info['repo']}/pull/{pr_info['number']}",
        'pr_title': pr_info['title'],
        'pr_author': pr_info['author']['login'],
        'comment_url': comment['url'],
        'comment_author': comment['author'],
        'rule_id': rule_id,
        'sample_file': str(filepath.relative_to(output_dir)),
        'comment_body': comment['body'],
        'diff_hunk': comment.get('diff_hunk', ''),
        'file_path': file_context.get('path') if file_context else None,
        'line_number': comment.get('line')
    }
    
    metadata_file = metadata_dir / f"{rule_id}_sample-{next_number}_metadata.json"
    with open(metadata_file, 'w') as f:
        json.dump(metadata, f, indent=2)
    
    return filepath


def run_evaluation_on_case(pr_info: Dict[str, Any], rule_id: str, file_context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    """Run the evaluation on the specific case to test it."""
    if not file_context or not file_context.get('path'):
        return {'error': 'No file context available for evaluation'}
    
    try:
        # Import the analysis function
        from codequality.pr_analysis import analyze_pr
        
        # Run analysis on the specific file
        findings = analyze_pr(
            file_context['path'],
            file_context.get('base_content', ''),
            file_context.get('head_content', ''),
            [rule_id]
        )
        
        return {
            'rule_id': rule_id,
            'findings': findings,
            'triggered': len(findings) > 0
        }
        
    except Exception as e:
        return {'error': f'Evaluation failed: {str(e)}'}


def display_evaluation_result(result: Dict[str, Any], should_trigger: bool, reason: str) -> bool:
    """Display evaluation result and return whether it matches expectation."""
    if 'error' in result:
        print(f"\n❌ Evaluation error: {result['error']}")
        return False
    
    triggered = result['triggered']
    findings = result['findings']
    
    print(f"\n📊 Evaluation Result:")
    print(f"   Rule triggered: {'Yes' if triggered else 'No'}")
    print(f"   Expected: {'Yes' if should_trigger and 'MISSING_RULE' not in reason else 'No'}")
    
    if triggered and findings:
        print(f"\n   Findings:")
        for finding in findings:
            print(f"   • Line {finding.get('line', '?')}: {finding.get('message', 'No message')}")
    
    # Check if result matches expectation
    if 'MISSING_RULE' in reason:
        print(f"\n⚠️  This is a missing rule case - rule development needed")
        return False
    elif triggered == should_trigger:
        print(f"\n✅ Result matches expectation!")
        return True
    else:
        print(f"\n❌ Result does NOT match expectation!")
        return False


def main():
    """Main entry point for interactive PR feedback collection."""
    parser = argparse.ArgumentParser(
        description='PR Feedback - Interactive tool for adding PR feedback to evaluation dataset',
        epilog="""
Examples:
  ./pr_feedback.py https://github.com/owner/repo/pull/123
  ./pr_feedback.py https://github.com/owner/repo/pull/123 --no-run
  ./pr_feedback.py https://github.com/owner/repo/pull/123 --output-dir my_cases
        """,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument(
        'pr_url',
        help='GitHub PR URL to process'
    )
    
    parser.add_argument(
        '--output-dir',
        type=Path,
        default=Path('evaluation_cases'),
        help='Directory to save evaluation cases (default: evaluation_cases)'
    )
    
    parser.add_argument(
        '--no-run',
        action='store_true',
        help='Skip running evaluation after adding case'
    )
    
    args = parser.parse_args()
    
    try:
        # Clear screen for better UX
        print("\033[2J\033[H")
        
        # Validate environment
        validate_environment()
        
        # Get PR info
        pr_info = get_pr_info(args.pr_url)
        owner, repo, pr_number = pr_info['owner'], pr_info['repo'], pr_info['number']
        
        print(f"📌 PR #{pr_number}: {pr_info['title']}")
        print(f"👤 Author: {pr_info['author']['login']} | 📁 Files: {len(pr_info.get('files', []))}")
        
        # Get comments
        comments = get_pr_comments(owner, repo, pr_number)
        
        if not comments:
            print("\n❌ No comments found in this PR.")
            return 1
        
        print(f"\n💬 Found {len(comments)} comments\n")
        
        # Select comments using UI
        selected_comments = select_comments_ui(comments, pr_info)
        if not selected_comments:
            print("\n👋 No comments selected. Exiting.")
            return 0
        
        # Get available rules
        available_rules = get_available_rules()
        if not available_rules:
            print("❌ Error: No rules available")
            return 1
        
        # Process each selected comment
        total_cases = 0
        successful_cases = 0
        
        for comment_idx, selected_comment in enumerate(selected_comments, 1):
            print(f"\n\n{'─'*80}")
            print(f"📝 Processing comment {comment_idx}/{len(selected_comments)}")
            
            # Select rule using UI with comment context
            selected_rule = select_rule_ui(available_rules, selected_comment, pr_info)
            if not selected_rule:
                print("\n⏭️  Skipping this comment (no rule selected).")
                continue
            
            # Get ground truth using UI
            ground_truth = get_ground_truth_ui(selected_comment, selected_rule)
            if not ground_truth:
                print("\n⏭️  Skipping this comment (no ground truth provided).")
                continue
            
            should_trigger, reason = ground_truth
            
            # Get file context if it's a review comment
            file_context = None
            if selected_comment['type'] == 'review' and selected_comment.get('path'):
                file_context = get_file_context(pr_info, selected_comment)
            
            # Save evaluation case
            case_file = save_evaluation_case(
                pr_info,
                selected_comment,
                selected_rule,
                should_trigger,
                reason,
                file_context,
                args.output_dir
            )
            
            print(f"\n💾 Saved to dataset: {case_file.relative_to(args.output_dir)}")
            total_cases += 1
            
            # Run evaluation if requested
            if not args.no_run and file_context:
                result = run_evaluation_on_case(pr_info, selected_rule, file_context)
                if display_evaluation_result(result, should_trigger, reason):
                    successful_cases += 1
        
        # Summary
        print(f"\n\n{'='*80}")
        print(f"📊 Summary: Processed {total_cases} case(s)")
        if total_cases > 0 and not args.no_run:
            success_rate = successful_cases / total_cases * 100
            print(f"✅ Success rate: {successful_cases}/{total_cases} ({success_rate:.1f}%)")
        print(f"💾 Dataset files saved to: {args.output_dir}/datasets/")
        print(f"📋 Metadata saved to: {args.output_dir}/metadata/")
        
        return 0
        
    except GitHubCliError as e:
        print(f"\n❌ Error: {e}")
        return 1
    except KeyboardInterrupt:
        print("\n\n👋 Operation cancelled")
        return 1
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())