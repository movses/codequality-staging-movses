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
import os


# Import the YAML converter from the lib module
from lib.convert_yaml_format import convert_yaml_string



# Add parent and src directories to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / "src"))

from gh_utils import (
    validate_environment, get_pr_info, get_file_at_commit,
    GitHubCliError
)

# Import from centralized configuration
try:
    from lib.config import get_cached_rule_ids
    get_available_rules = get_cached_rule_ids
except ImportError:
    # Fallback to direct import if lib not available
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


# Only define get_available_rules if we couldn't import from lib.config
if 'get_available_rules' not in globals():
    def get_available_rules() -> List[str]:
        """Get list of available rule IDs."""
        try:
            rules = get_rules()
            return list(rules.keys())
        except Exception as e:
            print(f"Warning: Could not load rules: {e}")
            return []


def get_pr_comments(owner: str, repo: str, pr_number: int) -> List[Dict[str, Any]]:
    """Fetch all comments from a PR using GitHub CLI, filtered to Aikido bot only."""
    try:
        # Filter for aikido-pr-checks[bot] comments only
        target_author = "aikido-pr-checks[bot]"
        
        # Get issue comments (general PR comments) with pagination, filtered by author
        cmd = ['gh', 'api', '--paginate', f'repos/{owner}/{repo}/issues/{pr_number}/comments',
               '--jq', f'.[] | select(.user.login == "{target_author}") | {{id, body, user: .user.login, created_at, html_url}}']
        
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        issue_comments = []
        if result.returncode == 0 and result.stdout.strip():
            for line in result.stdout.strip().split('\n'):
                if line:
                    try:
                        issue_comments.append(json.loads(line))
                    except json.JSONDecodeError:
                        continue
        
        # Get review comments (inline code comments) with pagination, filtered by author
        cmd = ['gh', 'api', '--paginate', f'repos/{owner}/{repo}/pulls/{pr_number}/comments',
               '--jq', f'.[] | select(.user.login == "{target_author}") | {{id, body, user: .user.login, path, line, original_line, created_at, html_url, diff_hunk}}']
        
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        review_comments = []
        if result.returncode == 0 and result.stdout.strip():
            for line in result.stdout.strip().split('\n'):
                if line:
                    try:
                        review_comments.append(json.loads(line))
                    except json.JSONDecodeError:
                        continue

        # Also get review summary comments (overall review comments), filtered by author
        cmd = ['gh', 'api', '--paginate', f'repos/{owner}/{repo}/pulls/{pr_number}/reviews',
               '--jq', f'.[] | select(.user.login == "{target_author}" and .body != null and .body != "") | {{id, body, user: .user.login, created_at, html_url, state}}']
        
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        review_summary_comments = []
        if result.returncode == 0 and result.stdout.strip():
            for line in result.stdout.strip().split('\n'):
                if line:
                    try:
                        review_summary_comments.append(json.loads(line))
                    except json.JSONDecodeError:
                        continue
        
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
        
        # Add review comments (inline code comments)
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
        
        # Add review summary comments (overall review comments)
        for comment in review_summary_comments:
            all_comments.append({
                'type': 'review_summary',
                'id': comment['id'],
                'body': comment['body'],
                'author': comment['user'],
                'created_at': comment['created_at'],
                'url': comment['html_url'],
                'state': comment.get('state', 'COMMENTED')
            })
        
        print(f"🤖 Found Aikido bot comments - Issue: {len(issue_comments)}, Review: {len(review_comments)}, Review Summary: {len(review_summary_comments)}, Total: {len(all_comments)}")
        
        # Sort by creation time
        all_comments.sort(key=lambda x: x['created_at'])
        
        return all_comments
        
    except Exception as e:
        print(f"Error fetching comments: {e}")
        import traceback
        traceback.print_exc()
        return []


def format_comment_for_display(comment: Dict[str, Any], index: int) -> str:
    """Format a comment for display in the picker."""
    parts = [f"#{index + 1}"]
    
    # Add author
    parts.append(f"[{comment['author']}]")
    
    # Add type indicator
    if comment['type'] == 'review':
        parts.append("📝")  # Inline code comment
    elif comment['type'] == 'review_summary':
        state = comment.get('state', 'COMMENTED')
        if state == 'APPROVED':
            parts.append("✅")
        elif state == 'REQUEST_CHANGES':
            parts.append("🔴")
        else:
            parts.append("💬")  # General review comment
    else:
        parts.append("💭")  # Issue comment
    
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
        
        # Display comment type
        comment_type = comment.get('type', 'unknown')
        if comment_type == 'review':
            print(f"Type: 📝 Inline code comment")
        elif comment_type == 'review_summary':
            state = comment.get('state', 'COMMENTED')
            state_icon = "✅" if state == "APPROVED" else "🔴" if state == "REQUEST_CHANGES" else "💬"
            print(f"Type: {state_icon} Review summary ({state})")
        elif comment_type == 'issue':
            print(f"Type: 💭 General PR comment")
        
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


def display_file_details(file_info: Dict[str, Any], pr_info: Dict[str, Any]) -> None:
    """Display file details and changes."""
    try:
        print("="*80)
        file_path = file_info['path']
        status = file_info.get('status', 'modified')
        
        # Display basic file info
        status_icon = {'added': '🆕', 'removed': '🗑️', 'modified': '📝', 'renamed': '📝'}.get(status, '📄')
        print(f"File: {status_icon} {file_path}")
        print(f"Status: {status.title()}")
        
        # Try to show the file diff
        try:
            owner = pr_info['owner']
            repo = pr_info['repo']
            pr_number = pr_info['number']
            
            # Get file content at base and head commits
            base_sha = pr_info['baseRefOid']
            head_sha = pr_info['headRefOid']
            
            print(f"\nFile changes:")
            print("-"*80)
            
            # Get file context using existing function
            file_context = get_file_context_for_file(pr_info, file_info)
            if file_context:
                base_content = file_context.get('base_content', '')
                head_content = file_context.get('head_content', '')
                
                # Show a preview of the changes (first 20 lines)
                base_lines = base_content.split('\n')[:20] if base_content else []
                head_lines = head_content.split('\n')[:20] if head_content else []
                
                if status == 'added':
                    print("📁 New file added:")
                    for i, line in enumerate(head_lines[:10], 1):
                        print(f"\033[32m+{i:3d}: {line}\033[0m")
                    if len(head_lines) > 10:
                        print(f"... and {len(head_content.split('\n')) - 10} more lines")
                elif status == 'removed':
                    print("🗑️ File removed:")
                    for i, line in enumerate(base_lines[:10], 1):
                        print(f"\033[31m-{i:3d}: {line}\033[0m")
                    if len(base_lines) > 10:
                        print(f"... and {len(base_content.split('\n')) - 10} more lines")
                else:
                    print("📝 File modified (showing first few lines of each version):")
                    print("\n🔴 Before:")
                    for i, line in enumerate(base_lines[:5], 1):
                        print(f"  {i:3d}: {line}")
                    if len(base_lines) > 5:
                        print(f"  ... and {len(base_content.split('\n')) - 5} more lines")
                    
                    print("\n🟢 After:")
                    for i, line in enumerate(head_lines[:5], 1):
                        print(f"  {i:3d}: {line}")
                    if len(head_lines) > 5:
                        print(f"  ... and {len(head_content.split('\n')) - 5} more lines")
            else:
                print("❌ Could not retrieve file content for preview")
                
        except Exception as e:
            print(f"❌ Could not show file diff: {e}")
        
        print("="*80)
    except Exception as e:
        print(f"Error in display_file_details: {e}")
        print(f"File data: {file_info}")
        import traceback
        traceback.print_exc()


def select_comments_ui(comments: List[Dict[str, Any]], pr_info: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Select multiple comments using improved UI picker with search and better UX."""
    if not comments:
        return []
    
    print(f"\n🤖 Found {len(comments)} Aikido bot comments in PR #{pr_info['number']}")
    print("💡 You can select multiple comments by repeating the selection process")
    
    selected_comments = []
    available_comments = list(enumerate(comments))  # Keep track of available comments
    
    while True:
        if not available_comments:
            print("\n✅ All comments have been processed!")
            break
            
        # Show current selection status
        if selected_comments:
            print(f"\n📌 Currently selected: {len(selected_comments)} comment(s)")
            print("   Selected comments:")
            for i, comment in enumerate(selected_comments, 1):
                author = comment.get('author', 'Unknown')
                body_preview = comment['body'].replace('\n', ' ').strip()[:60] + "..."
                print(f"   {i}. [{author}] {body_preview}")
        
        # Create choices for remaining comments
        choices = []
        for idx, comment in available_comments:
            choice_text = format_comment_for_display(comment, idx)
            choices.append(Choice(title=choice_text, value=idx))
        
        # Add management options
        choices.extend([
            Choice(title="─" * 60, value=None, disabled=True),
            Choice(title="✅ Done selecting (proceed with selected comments)", value="done"),
        ])
        
        if selected_comments:
            choices.extend([
                Choice(title="🔍 View selected comments details", value="view_selected"),
                Choice(title="🗑️  Clear all selections", value="clear_all"),
            ])
            
        choices.append(Choice(title="❌ Cancel and exit", value="cancel"))
        
        try:
            # Use select with search capability - ensure search is enabled
            selection = questionary.select(
                f"Select a comment to add ({len(available_comments)} remaining):",
                choices=choices,
                style=custom_style,
                use_shortcuts=True,
                use_arrow_keys=True,
                instruction="(type to search, ↑/↓ navigate filtered results, ENTER select)"
            ).ask()
            
            if selection is None or selection == "cancel":
                # Ask for confirmation before canceling
                if selected_comments:
                    confirm = questionary.confirm(
                        f"Cancel and lose {len(selected_comments)} selected comment(s)?",
                        style=custom_style
                    ).ask()
                    if confirm:
                        return []
                    else:
                        continue
                else:
                    return []
                    
            elif selection == "done":
                if not selected_comments:
                    print("\n⚠️  No comments selected yet. Please select at least one comment or choose 'Cancel and exit'.")
                    continue
                break
                
            elif selection == "view_selected":
                if selected_comments:
                    print(f"\n📋 Viewing {len(selected_comments)} selected comment(s):")
                    try:
                        for comment in selected_comments:
                            display_comment_details(comment, pr_info)
                    except Exception as e:
                        print(f"Error displaying comment details: {e}")
                continue
                
            elif selection == "clear_all":
                confirm = questionary.confirm(
                    f"Clear all {len(selected_comments)} selected comment(s)?",
                    style=custom_style
                ).ask()
                if confirm:
                    # Return comments to available list
                    for comment in selected_comments:
                        for i, (idx, c) in enumerate(comments):
                            if c == comment:
                                available_comments.append((idx, c))
                                break
                    selected_comments = []
                    available_comments.sort()  # Keep original order
                continue
                
            else:
                # A comment was selected
                comment_idx = selection
                # Find and move the comment from available to selected
                comment_to_add = None
                for i, (idx, comment) in enumerate(available_comments):
                    if idx == comment_idx:
                        comment_to_add = comment
                        available_comments.pop(i)
                        break
                
                if comment_to_add:
                    selected_comments.append(comment_to_add)
                    
                    # Show the comment details immediately
                    try:
                        display_comment_details(comment_to_add, pr_info)
                    except Exception as e:
                        print(f"Error displaying comment details: {e}")
                        
                    # Ask if they want to continue selecting
                    if available_comments:  # Only ask if there are more comments
                        continue_selecting = questionary.confirm(
                            "Select another comment?",
                            style=custom_style,
                            default=True
                        ).ask()
                        if not continue_selecting:
                            break
                    
        except KeyboardInterrupt:
            if selected_comments:
                print(f"\n\n⚠️  Interrupted with {len(selected_comments)} comment(s) selected.")
                keep = questionary.confirm(
                    "Keep selected comments and continue?",
                    style=custom_style
                ).ask()
                if keep:
                    break
            return []
        except Exception as e:
            # Fallback to simple numbered selection
            return select_comments_fallback(comments, pr_info)
    
    # Final summary
    if selected_comments:
        print(f"\n🎯 Final selection: {len(selected_comments)} comment(s) ready for processing")
    
    return selected_comments


def select_files_ui(files: List[Dict[str, Any]], pr_info: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Select multiple files using UI picker."""
    if not files:
        print("❌ No files found in this PR")
        return []
    
    print(f"\n📁 Found {len(files)} changed files in PR #{pr_info['number']}")
    
    # Custom style for questionary
    custom_style = questionary.Style([
        ('question', 'bold fg:blue'),
        ('pointer', 'fg:cyan'),
        ('checkbox', 'fg:yellow'),
        ('checked', 'fg:green bold'),
        ('answer', 'fg:green'),
        ('highlighted', 'fg:cyan bold'),
        ('instruction', 'fg:gray italic')
    ])
    
    selected_files = []
    
    while True:
        # Create choices list
        choices = []
        
        # Add file options
        for i, file_info in enumerate(files):
            file_path = file_info['path']
            status = file_info.get('status', 'modified')
            status_icon = {'added': '🆕', 'removed': '🗑️', 'modified': '📝', 'renamed': '📝'}.get(status, '📄')
            
            is_selected = file_info in selected_files
            checkbox = "☑️" if is_selected else "☐"
            display_text = f"{checkbox} {status_icon} {file_path} ({status})"
            choices.append(questionary.Choice(title=display_text, value=f"file_{i}"))
        
        # Add control options
        choices.extend([
            questionary.Separator(),
            questionary.Choice(title="✅ Done with selection", value="done"),
            questionary.Choice(title="👀 View selected files", value="view_selected"),
            questionary.Choice(title="🧹 Clear all selections", value="clear_all"),
            questionary.Choice(title="❌ Cancel and exit", value="cancel")
        ])
        
        # Show selection UI
        selection = questionary.select(
            f"Select files to create test cases for (currently selected: {len(selected_files)}):",
            choices=choices,
            style=custom_style,
            instruction="Use ↑↓ to navigate, Enter to select/deselect files"
        ).ask()
        
        if selection is None or selection == "cancel":
            confirm = questionary.confirm(
                "Cancel file selection and exit?",
                style=custom_style,
                default=False
            ).ask()
            if confirm:
                return []
            else:
                continue
        elif selection == "done":
            if not selected_files:
                print("\n⚠️  No files selected yet. Please select at least one file or choose 'Cancel and exit'.")
                continue
            break
        elif selection == "view_selected":
            if selected_files:
                print(f"\n📋 Selected {len(selected_files)} file(s):")
                for file_info in selected_files:
                    status = file_info.get('status', 'modified')
                    print(f"  📁 {file_info['path']} ({status})")
            else:
                print("\n📋 No files selected yet.")
            continue
        elif selection == "clear_all":
            if selected_files:
                confirm = questionary.confirm(
                    f"Clear all {len(selected_files)} selected file(s)?",
                    style=custom_style
                ).ask()
                if confirm:
                    selected_files.clear()
            continue
        elif selection.startswith("file_"):
            # Toggle file selection
            file_index = int(selection.split("_")[1])
            file_info = files[file_index]
            
            if file_info in selected_files:
                selected_files.remove(file_info)
                print(f"➖ Removed: {file_info['path']}")
            else:
                selected_files.append(file_info)
                print(f"➕ Added: {file_info['path']}")
            continue
    
    if selected_files:
        print(f"\n🎯 Final selection: {len(selected_files)} file(s) ready for processing")
    
    return selected_files


def select_comments_fallback(comments: List[Dict[str, Any]], pr_info: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Fallback comment selection using simple text input."""
    print(f"\nFallback mode: Select comments by number")
    print(f"Available comments in PR #{pr_info['number']}:")
    
    for i, comment in enumerate(comments):
        author = comment.get('author', 'Unknown')
        comment_type = comment.get('type', 'unknown')
        body_preview = comment['body'].replace('\n', ' ').strip()[:80] + "..."
        file_info = ""
        if comment_type == 'review' and comment.get('path'):
            file_info = f" | {comment['path']}"
            if comment.get('line'):
                file_info += f":L{comment['line']}"
        
        print(f"  {i+1:2d}. [{author}]{file_info} - {body_preview}")
    
    selected_comments = []
    while True:
        try:
            choice = input(f"\nEnter comment numbers (1-{len(comments)}, comma-separated) or 'done': ").strip()
            
            if choice.lower() in ['done', 'finish', 'exit', '']:
                break
                
            # Parse numbers
            try:
                numbers = [int(x.strip()) for x in choice.split(',') if x.strip()]
                invalid_numbers = [n for n in numbers if n < 1 or n > len(comments)]
                
                if invalid_numbers:
                    print(f"Invalid numbers: {invalid_numbers}. Must be between 1 and {len(comments)}")
                    continue
                
                # Add selected comments
                for num in numbers:
                    comment = comments[num - 1]
                    if comment not in selected_comments:
                        selected_comments.append(comment)
                        print(f"✅ Added comment #{num}")
                    else:
                        print(f"⚠️  Comment #{num} already selected")
                        
                print(f"\nCurrently selected: {len(selected_comments)} comment(s)")
                
            except ValueError:
                print("Invalid input. Enter numbers separated by commas, or 'done' to finish.")
                continue
                
        except KeyboardInterrupt:
            return []
    
    return selected_comments


def select_rule_ui(available_rules: List[str], comment: Dict[str, Any], pr_info: Dict[str, Any], prompt_text: str = "SELECTING RULE FOR THIS COMMENT") -> Optional[str]:
    """[DEPRECATED] Select a rule using UI picker with comment context. 
    
    Use select_rules_ui() instead - it handles both single and multi-rule selection.
    This function is kept for backward compatibility only.
    """
    # Display the comment details again for context
    print("\n" + "="*80)
    print(f"🔍 {prompt_text.upper()}:")
    display_comment_details(comment, pr_info)
    
    # Show total number of rules available
    print(f"\n📋 {len(available_rules)} rules available")
    
    # Group rules by category for better organization
    rule_categories = {}
    for rule in sorted(available_rules):
        # Extract category from rule name (e.g., AIK_AI_deep_indentation -> deep_indentation)
        parts = rule.split('_')
        if len(parts) > 2:
            category = '_'.join(parts[2:])
        else:
            category = rule
        
        rule_categories[rule] = category
    
    # Sort rules by category, then by name
    sorted_rules = sorted(available_rules, key=lambda r: (rule_categories[r], r))
    
    # Create choices with simple one-liner format
    choices = []
    for rule in sorted_rules:
        # Format as: rule_id - Human Readable Name
        if rule.startswith('AIK_AI_'):
            human_name = rule.replace('AIK_AI_', '').replace('_', ' ').title()
            display_name = f"{rule} - {human_name}"
        else:
            display_name = rule
        
        choices.append(Choice(title=display_name, value=rule))
    
    # Use a more robust selection method with enhanced search
    try:
        selected = questionary.select(
            f"Select the rule this comment relates to ({len(available_rules)} rules available):",
            choices=choices,
            style=custom_style,
            use_shortcuts=True,  # Enable shortcuts for search
            use_arrow_keys=True,
            instruction="(type to search, ↑/↓ navigate filtered results, ENTER select, Ctrl+C cancel)"
        ).ask()
        
        return selected
        
    except KeyboardInterrupt:
        return None
    except Exception as e:
        # Fallback to enhanced text input with search if UI fails
        return select_rule_with_search_fallback(sorted_rules)


def select_rules_ui(available_rules: List[str], item: Dict[str, Any], pr_info: Dict[str, Any]) -> List[str]:
    """Select one or multiple rules using checkbox-style interface."""
    print("\n" + "="*80)
    
    # Check if this is a file or comment (backward compatibility)
    if 'path' in item and 'status' in item:
        # This is a file
        print("🔍 SELECTING RULES FOR THIS FILE:")
        display_file_details(item, pr_info)
    else:
        # This is a comment (legacy support)
        print("🔍 SELECTING RULES FOR THIS COMMENT:")
        display_comment_details(item, pr_info)
    
    if 'path' in item and 'status' in item:
        print(f"\n📋 Select rules that apply to this file ({len(available_rules)} available)")
        print("💡 You can select one or multiple rules - the system will automatically route correctly")
    else:
        print(f"\n📋 Select rules that apply to this comment ({len(available_rules)} available)")
        print("💡 You can select one or multiple rules - the system will automatically route correctly")
    
    # Group rules by category for better organization
    rule_categories = {}
    for rule in sorted(available_rules):
        # Extract category from rule name (e.g., AIK_AI_deep_indentation -> deep_indentation)
        parts = rule.split('_')
        if len(parts) > 2:
            category = '_'.join(parts[2:])
        else:
            category = rule
        rule_categories[rule] = category
    
    # Sort rules by category, then by name
    sorted_rules = sorted(available_rules, key=lambda r: (rule_categories[r], r))
    
    selected_rules = []
    available_rule_list = sorted_rules.copy()
    
    while True:
        if not available_rule_list:
            print("\n✅ All rules have been processed!")
            break
            
        # Show current selection status
        if selected_rules:
            print(f"\n📌 Currently selected: {len(selected_rules)} rule(s)")
            print("   Selected rules:")
            for i, rule in enumerate(selected_rules, 1):
                readable_name = rule.replace('AIK_AI_', '').replace('_', ' ').title()
                print(f"   {i}. {rule} - {readable_name}")
        
        # Create choices for remaining rules
        choices = []
        for rule in available_rule_list:
            # Format as: rule_id - Human Readable Name
            readable_name = rule.replace('AIK_AI_', '').replace('_', ' ').title()
            choice_text = f"{rule} - {readable_name}"
            choices.append(Choice(title=choice_text, value=rule))
        
        # Add management options
        choices.extend([
            Choice(title="─" * 60, value=None, disabled=True),
            Choice(title="✅ Done selecting (proceed with selected rules)", value="done"),
        ])
        
        if selected_rules:
            choices.extend([
                Choice(title="🔍 View selected rules details", value="view_selected"),
                Choice(title="🗑️  Clear all selections", value="clear_all"),
            ])
            
        choices.append(Choice(title="❌ Cancel and exit", value="cancel"))
        
        try:
            # Use select with search capability
            selection = questionary.select(
                f"Select a rule to add ({len(available_rule_list)} remaining):",
                choices=choices,
                use_shortcuts=True,
                style=custom_style
            ).ask()
            
            if not selection:
                break
                
            if selection == "done":
                break
            elif selection == "cancel":
                print("\n👋 Rule selection cancelled.")
                return []
            elif selection == "clear_all":
                if selected_rules:
                    confirm_clear = questionary.confirm(
                        f"Clear all {len(selected_rules)} selected rules?",
                        default=False,
                        style=custom_style
                    ).ask()
                    if confirm_clear:
                        # Re-add all rules to available list
                        available_rule_list = sorted_rules.copy()
                        selected_rules = []
                        print("🗑️  All selections cleared.")
                continue
            elif selection == "view_selected":
                if selected_rules:
                    print(f"\n📋 Selected Rules ({len(selected_rules)}):")
                    for i, rule in enumerate(selected_rules, 1):
                        readable_name = rule.replace('AIK_AI_', '').replace('_', ' ').title()
                        print(f"  {i}. {rule} - {readable_name}")
                else:
                    print("\n📋 No rules selected yet.")
                input("\nPress Enter to continue...")
                continue
            else:
                # Rule selected
                if selection in available_rule_list:
                    selected_rules.append(selection)
                    available_rule_list.remove(selection)
                    readable_name = selection.replace('AIK_AI_', '').replace('_', ' ').title()
                    print(f"✅ Added: {selection} - {readable_name}")
                    
        except KeyboardInterrupt:
            print("\n👋 Rule selection cancelled.")
            return []
        except Exception as e:
            print(f"⚠️  Selection error: {e}")
            # Fallback to simple selection
            break
    
    if not selected_rules:
        print("\n❌ No rules selected.")
        return []
    
    # Determine test type based on selection
    test_type = "single-rule" if len(selected_rules) == 1 else "multi-rule"
    print(f"\n🎯 Final selection: {len(selected_rules)} rule(s) → {test_type} test")
    for i, rule in enumerate(selected_rules, 1):
        readable_name = rule.replace('AIK_AI_', '').replace('_', ' ').title()
        print(f"  {i}. {rule} - {readable_name}")
        
    return selected_rules


def select_rule_with_search_fallback(sorted_rules: List[str]) -> Optional[str]:
    """Enhanced fallback rule selection with search functionality."""
    print(f"\n🔍 Rule Selection (Search Mode)")
    print(f"Available: {len(sorted_rules)} rules")
    print("Commands:")
    print("  - Type part of rule name to search (e.g., 'indent', 'comment', 'long')")
    print("  - Type number to select directly")
    print("  - Type 'list' to show all rules")
    print("  - Type 'quit' or Ctrl+C to cancel")
    
    while True:
        try:
            choice = input(f"\nSearch/Select rule: ").strip()
            
            if choice.lower() in ['quit', 'exit', 'cancel']:
                return None
                
            if choice.lower() == 'list':
                print("\nAll available rules:")
                for i, rule in enumerate(sorted_rules, 1):
                    short_name = rule.replace('AIK_AI_', '').replace('_', ' ').title()
                    print(f"  {i:2d}. {rule} - {short_name}")
                continue
            
            # Try parsing as number
            if choice.isdigit():
                idx = int(choice) - 1
                if 0 <= idx < len(sorted_rules):
                    selected = sorted_rules[idx]
                    short_name = selected.replace('AIK_AI_', '').replace('_', ' ').title()
                    print(f"✅ Selected: {selected} - {short_name}")
                    return selected
                else:
                    print(f"❌ Invalid number. Must be between 1 and {len(sorted_rules)}")
                    continue
            
            # Search in both rule ID and human name
            search_term = choice.lower()
            matches = []
            for rule in sorted_rules:
                rule_lower = rule.lower()
                human_name_lower = rule.replace('AIK_AI_', '').replace('_', ' ').lower()
                
                if (search_term in rule_lower or 
                    search_term in human_name_lower or
                    any(search_term in word for word in human_name_lower.split())):
                    matches.append(rule)
            
            if len(matches) == 0:
                print(f"❌ No rules found matching '{choice}'. Try different keywords.")
                continue
            elif len(matches) == 1:
                selected = matches[0]
                short_name = selected.replace('AIK_AI_', '').replace('_', ' ').title()
                print(f"✅ Found and selected: {selected} - {short_name}")
                return selected
            else:
                print(f"🔍 Found {len(matches)} matches:")
                for i, rule in enumerate(matches, 1):
                    short_name = rule.replace('AIK_AI_', '').replace('_', ' ').title()
                    print(f"  {i}. {rule} - {short_name}")
                
                # Ask user to be more specific or select from matches
                sub_choice = input(f"Enter number (1-{len(matches)}) or refine search: ").strip()
                
                if sub_choice.isdigit():
                    idx = int(sub_choice) - 1
                    if 0 <= idx < len(matches):
                        selected = matches[idx]
                        short_name = selected.replace('AIK_AI_', '').replace('_', ' ').title()
                        print(f"✅ Selected: {selected} - {short_name}")
                        return selected
                    else:
                        print(f"❌ Invalid number. Must be between 1 and {len(matches)}")
                        continue
                # If not a number, treat as new search term
                choice = sub_choice
                continue
                
        except KeyboardInterrupt:
            return None
        except Exception as e:
            print(f"Error: {e}. Please try again.")


def get_ground_truth_ui(item: Dict[str, Any], rule: str) -> Optional[Tuple[bool, str]]:
    """Get ground truth using UI picker."""
    print(f"\n📝 Rule: {rule}")
    
    # Check if this is a file or comment
    if 'path' in item and 'status' in item:
        # This is a file
        print(f"📁 File: {item['path']} ({item.get('status', 'modified')})")
    else:
        # This is a comment (backward compatibility)
        print(f"💬 Comment: {item['body'][:100]}...")
    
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


def get_ground_truth_multi_ui(item: Dict[str, Any], selected_rules: List[str]) -> Optional[Tuple[Dict[str, bool], str]]:
    """Get ground truth for multiple rules using interactive UI."""
    print(f"\n📝 Collecting ground truth for {len(selected_rules)} rules:")
    for i, rule in enumerate(selected_rules, 1):
        print(f"  {i}. {rule}")
    print(f"\n💬 Comment: {comment['body'][:150]}...")
    
    ground_truth = {}
    overall_reason_parts = []
    
    for rule_idx, rule in enumerate(selected_rules, 1):
        print(f"\n" + "─" * 60)
        print(f"Rule {rule_idx}/{len(selected_rules)}: {rule}")
        
        # Use existing single-rule UI for each rule
        result = get_ground_truth_ui(comment, rule)
        if not result:
            print(f"⏭️  Skipping rule {rule} - no ground truth provided.")
            return None
            
        should_trigger, reason = result
        ground_truth[rule] = should_trigger
        overall_reason_parts.append(f"{rule}: {reason}")
    
    # Combine all reasons into one overall reason
    overall_reason = "; ".join(overall_reason_parts)
    
    print(f"\n🎯 Ground truth summary:")
    for rule, should_trigger in ground_truth.items():
        status = "✅ Should trigger" if should_trigger else "❌ Should not trigger"
        print(f"  • {rule}: {status}")
    
    return ground_truth, overall_reason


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


def get_file_context_for_file(pr_info: Dict[str, Any], file_info: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Get file content context for a changed file."""
    owner = pr_info['owner']
    repo = pr_info['repo']
    file_path = file_info['path']
    
    try:
        # Get file content at head commit
        head_content = get_file_at_commit(owner, repo, file_path, pr_info['headRefOid'])
        
        # Get file content at base commit (might not exist for new files)
        base_content = ''
        if file_info.get('status') != 'added':
            try:
                base_content = get_file_at_commit(owner, repo, file_path, pr_info['baseRefOid'])
            except:
                base_content = ''  # File might not exist in base
        
        return {
            'path': file_path,
            'head_content': head_content,
            'base_content': base_content,
            'status': file_info.get('status', 'modified')
        }
    except Exception as e:
        print(f"⚠️  Could not fetch file context for {file_path}: {e}")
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


def get_next_test_number(dataset_dir: Path) -> int:
    """Get the next available test number by scanning all existing test files."""
    test_numbers = []
    
    # Find all test files with numbers
    for yaml_file in dataset_dir.rglob("test-*.yaml"):
        match = re.search(r'test-(\d+)', yaml_file.name)
        if match:
            test_numbers.append(int(match.group(1)))
    
    # Return next number after highest found, or 145 if none found
    return max(test_numbers) + 1 if test_numbers else 145


def create_test_filename(test_number: int, rule_id: str, description: str = "") -> str:
    """Create a test filename following the naming convention."""
    # Extract the meaningful part of the rule name
    rule_suffix = rule_id.replace("AIK_AI_", "").replace("_", "-")
    
    # Clean description for filename
    if description:
        # Take first few words and clean them
        desc_words = description.lower().split()[:3]
        desc_part = "-".join(word.replace("'", "").replace('"', "") for word in desc_words)
        return f"test-{test_number:03d}-{rule_suffix}-{desc_part}.yaml"
    else:
        return f"test-{test_number:03d}-{rule_suffix}.yaml"


def determine_output_path(selected_rules: List[str], base_output_dir: Path) -> Path:
    """Determine where to save test case based on number of rules selected."""
    if len(selected_rules) == 1:
        # Single-rule: save to dataset/rules/RULE_NAME/
        rule_dir = base_output_dir / 'rules' / selected_rules[0]
        rule_dir.mkdir(parents=True, exist_ok=True)
        return rule_dir
    else:
        # Multi-rule: save to dataset/other/
        other_dir = base_output_dir / 'other'
            
        other_dir.mkdir(parents=True, exist_ok=True)
        return other_dir


def save_evaluation_case_multi(
    pr_info: Dict[str, Any],
    item: Dict[str, Any],
    selected_rules: List[str],
    ground_truth: Dict[str, bool],
    reason: str,
    file_context: Optional[Dict[str, Any]],
    output_dir: Path
) -> Path:
    """Save the evaluation case in YAML format with intelligent routing and expected_rules format."""
    # Determine output directory based on rule count
    target_dir = determine_output_path(selected_rules, output_dir)
    
    # Get next test number globally
    next_test_number = get_next_test_number(output_dir)
    
    # Detect language
    language = 'text'
    if file_context and file_context.get('path'):
        language = detect_language(file_context['path'])
    
    # Determine complexity based on code size and changes
    complexity = 'basic'
    if file_context:
        old_lines = len(file_context.get('base_content', '').split('\n'))
        new_lines = len(file_context.get('head_content', '').split('\n'))
        if old_lines > 50 or new_lines > 50:
            complexity = 'advanced'
        elif old_lines > 20 or new_lines > 20:
            complexity = 'intermediate'
    
    # Create dataset entry in the new format
    # Process multi-line strings to use block scalar format
    old_code = file_context.get('base_content', '').strip() if file_context else ''
    new_code = file_context.get('head_content', '').strip() if file_context else ''
    
    # Create notes based on item type
    if 'path' in item and 'status' in item:
        # This is a file
        file_path = item['path']
        status = item.get('status', 'modified')
        notes = f"From PR #{pr_info['number']} - File: {file_path} ({status})"
    else:
        # This is a comment (backward compatibility)
        comment_body = item['body'].replace('\n', ' ').strip()
        if len(comment_body) > 200:
            comment_body = comment_body[:197] + '...'
        notes = f"From PR #{pr_info['number']} - {item['author']}: {comment_body}"
    
    
    # Determine test type and create appropriate name
    test_type = 'single-rule' if len(selected_rules) == 1 else 'multi-rule'
    if test_type == 'single-rule':
        name = selected_rules[0]
        description = f"{reason} (PR #{pr_info['number']})"
    else:
        name = f"multi-rule-pr-{pr_info['number']}"
        rule_names = ', '.join(rule.replace('AIK_AI_', '') for rule in selected_rules)
        description = f"Multi-rule test: {rule_names} (PR #{pr_info['number']})"
    
    case_data = {
        'name': name,
        'description': description,
        'expected_rules': ground_truth,  # Use new format: {rule_name: boolean}
        'language': language,
        'old_code': old_code,
        'new_code': new_code,
        'notes': notes,
        'test_type': test_type,
        'rules': selected_rules,
        'categories': ['real-world-case', 'pr-feedback'],
        'complexity': complexity,
        'sources': ['team-feedback', f"pr-{pr_info['number']}"],
        'languages': [language]
    }
    
    # Handle special case for missing rules
    if 'MISSING_RULE' in reason:
        case_data['categories'].append('missing-rule')
        case_data['notes'] = f"MISSING RULE CASE: {reason}\n{case_data['notes']}"
    
    # Generate filename based on test type
    if test_type == 'single-rule':
        filename = create_test_filename(next_test_number, selected_rules[0], reason)
    else:
        # Multi-rule filename format: test-XXX-multi-rule-pr-NNNN-description.yaml
        desc_words = reason.lower().split()[:2]  # Shorter for multi-rule
        desc_part = "-".join(word.replace("'", "").replace('"', "") for word in desc_words)
        filename = f"test-{next_test_number:03d}-multi-rule-pr-{pr_info['number']}-{desc_part}.yaml"
    
    filepath = target_dir / filename
    
    # First save as regular YAML
    initial_yaml = yaml.dump(case_data, 
                             default_flow_style=False, 
                             sort_keys=False,
                             allow_unicode=True,
                             width=120,
                             indent=2)
    
    # Convert to proper multiline format using the converter
    formatted_yaml = convert_yaml_string(initial_yaml)
    
    # Write the formatted YAML to file
    with open(filepath, 'w') as f:
        f.write(formatted_yaml)
    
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
        default=Path('dataset'),
        help='Directory to save evaluation cases (default: dataset)'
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
        
        # Get changed files from PR
        files = pr_info.get('files', [])
        
        if not files:
            print("\n❌ No files found in this PR.")
            return 1
        
        # Select files using UI
        selected_files = select_files_ui(files, pr_info)
        if not selected_files:
            print("\n👋 No files selected. Exiting.")
            return 0
        
        # Get available rules
        available_rules = get_available_rules()
        if not available_rules:
            print("❌ Error: No rules available")
            return 1
        
        # Process each selected file
        total_cases = 0
        successful_cases = 0
        
        for file_idx, selected_file in enumerate(selected_files, 1):
            print(f"\n\n{'─'*80}")
            print(f"📁 Processing file {file_idx}/{len(selected_files)}: {selected_file['path']}")
            
            # Select rules for this file
            selected_rules = select_rules_ui(available_rules, selected_file, pr_info)
            if not selected_rules:
                print("\n⏭️  Skipping this file (no rules selected).")
                continue
            
            # Get ground truth using appropriate UI (single-rule or multi-rule)
            if len(selected_rules) == 1:
                # Single-rule mode - use existing UI
                single_ground_truth = get_ground_truth_ui(selected_file, selected_rules[0])
                if not single_ground_truth:
                    print("\n⏭️  Skipping this file (no ground truth provided).")
                    continue
                should_trigger, reason = single_ground_truth
                ground_truth_dict = {selected_rules[0]: should_trigger}
            else:
                # Multi-rule mode - use new multi-rule UI
                multi_ground_truth = get_ground_truth_multi_ui(selected_file, selected_rules)
                if not multi_ground_truth:
                    print("\n⏭️  Skipping this file (no ground truth provided).")
                    continue
                ground_truth_dict, reason = multi_ground_truth
            
            # Get file context for the selected file
            file_context = get_file_context_for_file(pr_info, selected_file)
            
            # Save evaluation case using new multi-rule function
            case_file = save_evaluation_case_multi(
                pr_info,
                selected_file,
                selected_rules,
                ground_truth_dict,
                reason,
                file_context,
                args.output_dir
            )
            
            relative_path = case_file.relative_to(args.output_dir.parent) if args.output_dir.parent in case_file.parents else case_file
            print(f"\n💾 Saved to: {relative_path}")
            total_cases += 1
            
            # Run evaluation if requested
            if not args.no_run and file_context:
                if len(selected_rules) == 1:
                    # Single-rule evaluation
                    result = run_evaluation_on_case(pr_info, selected_rules[0], file_context)
                    should_trigger = ground_truth_dict[selected_rules[0]]
                    if display_evaluation_result(result, should_trigger, reason):
                        successful_cases += 1
                else:
                    # Multi-rule evaluation - run each rule and show results
                    print(f"\n🔍 Running multi-rule evaluation...")
                    all_correct = True
                    for rule in selected_rules:
                        print(f"\n  Testing {rule}:")
                        result = run_evaluation_on_case(pr_info, rule, file_context)
                        expected = ground_truth_dict[rule]
                        if display_evaluation_result(result, expected, f"{rule}: {reason}"):
                            print(f"    ✅ {rule}: Correct")
                        else:
                            print(f"    ❌ {rule}: Incorrect") 
                            all_correct = False
                    
                    if all_correct:
                        successful_cases += 1
                        print(f"\n  🎯 Multi-rule test: ALL PASSED")
                    else:
                        print(f"\n  ⚠️ Multi-rule test: Some rules failed")
        
        # Summary
        print(f"\n\n{'='*80}")
        print(f"📊 Summary: Processed {total_cases} case(s)")
        if total_cases > 0 and not args.no_run:
            success_rate = successful_cases / total_cases * 100
            print(f"✅ Success rate: {successful_cases}/{total_cases} ({success_rate:.1f}%)")
        print(f"💾 Test files saved to: {args.output_dir}/ (single-rule: rules/, multi-rule: other/)")
        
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