#!/usr/bin/env python3
"""GitHub CLI utility functions for PR evaluation."""

import json
import subprocess
import base64
import re
from typing import Dict, Any, Optional, Tuple, List


class GitHubCliError(Exception):
    """Custom exception for GitHub CLI errors."""
    pass


def check_gh_auth() -> bool:
    """Verify gh CLI is installed and authenticated."""
    try:
        result = subprocess.run(['gh', 'auth', 'status'], 
                              capture_output=True, text=True, check=False)
        if result.returncode != 0:
            if 'not logged into any GitHub hosts' in result.stderr:
                raise GitHubCliError("Not authenticated. Run 'gh auth login' first.")
            else:
                raise GitHubCliError(f"GitHub CLI auth error: {result.stderr}")
        return True
    except FileNotFoundError:
        raise GitHubCliError("GitHub CLI (gh) not found. Install from https://cli.github.com/")


def parse_pr_url(pr_identifier: str) -> Tuple[Optional[str], Optional[str], int]:
    """Extract owner, repo, and PR number from GitHub URL or PR number.
    
    Args:
        pr_identifier: PR number (e.g., "990") or URL (e.g., "https://github.com/owner/repo/pull/990")
        
    Returns:
        Tuple of (owner, repo, pr_number). owner and repo are None if only PR number provided.
    """
    # If it's just a number, return it with None owner/repo
    if pr_identifier.isdigit():
        return None, None, int(pr_identifier)
    
    # Parse GitHub URL
    patterns = [
        r'https?://github\.com/([^/]+)/([^/]+)/pull/(\d+)',
        r'github\.com/([^/]+)/([^/]+)/pull/(\d+)',
        r'([^/]+)/([^/]+)#(\d+)',  # owner/repo#123 format
    ]
    
    for pattern in patterns:
        match = re.match(pattern, pr_identifier)
        if match:
            owner, repo, pr_number = match.groups()
            return owner, repo, int(pr_number)
    
    raise GitHubCliError(f"Invalid PR identifier format: {pr_identifier}")


def get_current_repo() -> Tuple[str, str]:
    """Get current repository owner and name from git remote."""
    try:
        result = subprocess.run(['git', 'remote', 'get-url', 'origin'], 
                              capture_output=True, text=True, check=True)
        remote_url = result.stdout.strip()
        
        # Parse various remote URL formats
        patterns = [
            r'https://github\.com/([^/]+)/(.+?)(?:\.git)?/?$',
            r'git@github\.com:([^/]+)/(.+?)(?:\.git)?/?$',
        ]
        
        for pattern in patterns:
            match = re.match(pattern, remote_url)
            if match:
                owner, repo = match.groups()
                # Remove .git suffix if present
                if repo.endswith('.git'):
                    repo = repo[:-4]
                repo = repo.rstrip('/')
                return owner, repo
                
        raise GitHubCliError(f"Could not parse repository from remote URL: {remote_url}")
        
    except subprocess.CalledProcessError:
        raise GitHubCliError("Not in a git repository or no origin remote found")


def get_pr_info(pr_identifier: str) -> Dict[str, Any]:
    """Get PR metadata from number or URL.
    
    Args:
        pr_identifier: PR number or GitHub URL
        
    Returns:
        Dictionary with PR information including baseRefOid, headRefOid, files, etc.
    """
    owner, repo, pr_number = parse_pr_url(pr_identifier)
    
    # If no owner/repo specified, get from current directory
    if not owner or not repo:
        owner, repo = get_current_repo()
    
    try:
        cmd = ['gh', 'pr', 'view', str(pr_number), 
               '--repo', f"{owner}/{repo}",
               '--json', 'baseRefOid,headRefOid,files,title,author,state,number']
        
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        pr_data = json.loads(result.stdout)
        
        # Add owner/repo info for later use
        pr_data['owner'] = owner
        pr_data['repo'] = repo
        
        return pr_data
        
    except subprocess.CalledProcessError as e:
        if 'pull request not found' in e.stderr.lower():
            raise GitHubCliError(f"PR #{pr_number} not found in {owner}/{repo}")
        else:
            raise GitHubCliError(f"Failed to get PR info: {e.stderr}")
    except json.JSONDecodeError as e:
        raise GitHubCliError(f"Failed to parse PR response: {e}")


def get_file_at_commit(owner: str, repo: str, file_path: str, commit_sha: str) -> str:
    """Get full file content at specific commit.
    
    Args:
        owner: Repository owner
        repo: Repository name
        file_path: Path to file in repository
        commit_sha: Git commit SHA
        
    Returns:
        File content as string, or empty string if file doesn't exist
    """
    try:
        # Use git tree API with recursive flag to find the file
        cmd = ['gh', 'api', f'repos/{owner}/{repo}/git/trees/{commit_sha}?recursive=1', 
               '--jq', f'.tree[] | select(.path == "{file_path}") | .sha']
        
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        
        if result.returncode == 0 and result.stdout.strip():
            blob_sha = result.stdout.strip()
            
            # Get the blob content
            cmd = ['gh', 'api', f'repos/{owner}/{repo}/git/blobs/{blob_sha}']
            result = subprocess.run(cmd, capture_output=True, text=True, check=False)
            
            if result.returncode == 0:
                blob_data = json.loads(result.stdout)
                
                # Check file size
                size = blob_data.get('size', 0)
                if size > 1024 * 1024:  # 1MB limit
                    print(f"Warning: Skipping large file {file_path} ({size} bytes)")
                    return ""
                
                # Decode base64 content
                if blob_data.get('encoding') == 'base64':
                    content_b64 = blob_data.get('content', '')
                    try:
                        content = base64.b64decode(content_b64).decode('utf-8')
                        return content
                    except UnicodeDecodeError:
                        print(f"Warning: Skipping binary file {file_path}")
                        return ""
        
        # Fallback: try to use raw content URL if we have access
        try:
            import urllib.request
            import urllib.error
            
            raw_url = f"https://raw.githubusercontent.com/{owner}/{repo}/{commit_sha}/{file_path}"
            req = urllib.request.Request(raw_url)
            
            # Use the same token that gh CLI uses
            token_cmd = ['gh', 'auth', 'token']
            token_result = subprocess.run(token_cmd, capture_output=True, text=True, check=False)
            if token_result.returncode == 0:
                token = token_result.stdout.strip()
                req.add_header('Authorization', f'token {token}')
            
            with urllib.request.urlopen(req, timeout=30) as response:
                if response.status == 200:
                    content = response.read().decode('utf-8')
                    return content
        except (urllib.error.URLError, UnicodeDecodeError, Exception):
            pass
        
        # Final fallback: try git show if we're in a repo
        cmd = ['git', 'show', f'{commit_sha}:{file_path}']
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        
        if result.returncode == 0:
            return result.stdout
        
        # File doesn't exist at this commit
        return ""
        
    except json.JSONDecodeError as e:
        print(f"Warning: JSON decode error for {file_path}: {e}")
        return ""
    except Exception as e:
        print(f"Warning: Failed to get file {file_path} at {commit_sha}: {e}")
        return ""


def validate_environment() -> None:
    """Validate that all required tools are available and configured."""
    # Check gh CLI
    check_gh_auth()
    
    # Check git
    try:
        subprocess.run(['git', '--version'], capture_output=True, check=True)
    except FileNotFoundError:
        raise GitHubCliError("Git not found. Please install Git.")
    except subprocess.CalledProcessError:
        raise GitHubCliError("Git command failed.")
    
    print("✓ Environment validation passed")


def get_changed_files(owner: str, repo: str, base_sha: str, head_sha: str) -> List[Dict[str, Any]]:
    """Get list of changed files between two commits using GitHub API.
    
    Args:
        owner: Repository owner
        repo: Repository name  
        base_sha: Base commit SHA
        head_sha: Head commit SHA
        
    Returns:
        List of file change information
    """
    try:
        cmd = ['gh', 'api', f'repos/{owner}/{repo}/compare/{base_sha}...{head_sha}',
               '--jq', '.files']
        
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        files_data = json.loads(result.stdout)
        
        return files_data
        
    except subprocess.CalledProcessError as e:
        raise GitHubCliError(f"Failed to get changed files: {e.stderr}")
    except json.JSONDecodeError as e:
        raise GitHubCliError(f"Failed to parse changed files response: {e}")