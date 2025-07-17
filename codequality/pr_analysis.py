import difflib
import sys
import os
import hashlib
from typing import List, Dict, Any, Set, Tuple
from .analyzer import analyze_file
from .code_types import CodequalityFinding, AnalysisResult, Finding


def log_info(message: str):
    print(f"[INFO] {message}", file=sys.stderr)


def log_error(message: str):
    print(f"[ERROR] {message}", file=sys.stderr)


def group_files_into_pairs(file_paths: List[str]) -> List[Tuple[str, str]]:
    """
    Group files into old/new pairs for analysis.
    
    Args:
        file_paths: List of file paths with commit prefixes like:
                   ['/tmp/tmpj0nug6nv/aikido_compare_startcommit/server.ts', '/tmp/tmpj0nug6nv/aikido_compare_endcommit/nested_assignment.ts', '/tmp/tmpj0nug6nv/aikido_compare_endcommit/server.ts']
    
    Returns:
        List of tuples (old_file_path, new_file_path) where:
        - old_file_path is the path to the file in the start commit (or empty string if no old file)
        - new_file_path is the path to the file in the end commit
    """
    # Extract commit prefixes and relative paths
    start_commit_files = {}
    end_commit_files = {}
    
    for file_path in file_paths:
        # Extract relative path using shared logic
        relative_path = extract_relative_path(file_path)
        
        # Check if it's a start or end commit file
        if relative_path.startswith('aikido_compare_startcommit/'):
            actual_relative_path = relative_path[len('aikido_compare_startcommit/'):]
            start_commit_files[actual_relative_path] = file_path
        elif relative_path.startswith('aikido_compare_endcommit/'):
            actual_relative_path = relative_path[len('aikido_compare_endcommit/'):]
            end_commit_files[actual_relative_path] = file_path
    
    # Create pairs
    pairs = []
    
    # Handle files that exist in both commits
    for relative_path in set(start_commit_files.keys()) & set(end_commit_files.keys()):
        pairs.append((start_commit_files[relative_path], end_commit_files[relative_path]))
    
    # Handle files that only exist in end commit (new files)
    for relative_path in set(end_commit_files.keys()) - set(start_commit_files.keys()):
        pairs.append(("", end_commit_files[relative_path]))
    
    
    return pairs


def get_changed_lines(old_content: str, new_content: str) -> Set[int]:
    """Get line numbers and diff between old and new content."""
    if not old_content and not new_content:
        return set()
    
    if not old_content:
        return set(range(1, len(new_content.splitlines()) + 1))
    
    if not new_content:
        return set()
    
    old_lines = old_content.splitlines()
    new_lines = new_content.splitlines()
    changed_lines = set()
    
    matcher = difflib.SequenceMatcher(None, old_lines, new_lines)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag in ('replace', 'insert'):
            for line_num in range(j1 + 1, j2 + 1):
                changed_lines.add(line_num)
    
    return changed_lines


def format_finding(finding: Finding, rule_id: str, file_content: str) -> CodequalityFinding:
    """Convert internal Finding to CodequalityFinding format."""
    lines = file_content.split('\n')
    
    snippet = ""
    if 1 <= finding.line <= len(lines):
        snippet = lines[finding.line - 1]
    
    end_column = max(0, len(snippet) - 1) if snippet else 0
    
    return CodequalityFinding(
        id=rule_id,
        reason=finding.msg,
        startLine=finding.line,
        startColumn=1,
        endColumn=end_column,
        snippet=snippet
    )


def analyze_pr(file_path: str, old_content: str, new_content: str) -> List[Dict[str, Any]]:
    try:
        log_info(f"Analyzing file: {file_path}, old_content: {len(old_content)} chars, new_content: {len(new_content)} chars")
        
        MAX_FILE_SIZE = 50000
        if len(new_content) > MAX_FILE_SIZE:
            log_error(f"File too large: {len(new_content)} chars > {MAX_FILE_SIZE}")
            return []
        
        if len(old_content) > MAX_FILE_SIZE:
            log_error(f"Old file too large: {len(old_content)} chars > {MAX_FILE_SIZE}")
            return []
        
        changed_lines = get_changed_lines(old_content, new_content)
                
        analysis_results = analyze_file(file_path, new_content, changed_lines=changed_lines)
        log_info(f"Analysis completed, got {len(analysis_results)} rule results")
        
        findings = []
        for result in analysis_results:
            if result.error:
                log_error(f"Analysis error for rule {result.rule_id}: {result.error}")
                continue
                
            for finding in result.findings:
                if finding.line in changed_lines:
                    formatted_finding = format_finding(finding, result.rule_id, new_content)
                    findings.append({
                        "id": formatted_finding.id,
                        "reason": formatted_finding.reason,
                        "startLine": formatted_finding.startLine,
                        "startColumn": formatted_finding.startColumn,
                        "endColumn": formatted_finding.endColumn,
                        "snippet": formatted_finding.snippet
                    })
        
        log_info(f"Returning {len(findings)} findings")

        return findings
        
    except Exception as e:
        log_error(f"Error in analyze_pr: {str(e)}")
        return []


def generate_fingerprint(finding: Dict[str, Any]) -> str:
    """Generate a unique fingerprint for a finding."""
    # Create a unique string based on finding properties
    fingerprint_data = f"{finding.get('id', '')}:{finding.get('startLine', '')}:{finding.get('reason', '')}:{finding.get('snippet', '')}"
    return hashlib.md5(fingerprint_data.encode()).hexdigest()


def extract_relative_path(file_path: str) -> str:
    """
    Extract the relative path from a file path by removing temp directory prefix.
    
    Args:
        file_path: Full file path that may include temp directory prefix
        
    Returns:
        Relative file path without temp directory prefix
    """
    # Look for commit prefixes in the path
    if '/aikido_compare_startcommit/' in file_path:
        parts = file_path.split('/aikido_compare_startcommit/')
        if len(parts) == 2:
            return f"aikido_compare_startcommit/{parts[1]}"
    elif '/aikido_compare_endcommit/' in file_path:
        parts = file_path.split('/aikido_compare_endcommit/')
        if len(parts) == 2:
            return f"aikido_compare_endcommit/{parts[1]}"
    
    # If no commit prefix found, return the original path
    return file_path




def wrap_into_sarif(ai_findings: List[Dict[str, Any]], file_path: str = None, sarif_results: Dict[str, Any] = None) -> Dict[str, Any]:
    for finding in ai_findings:
        # Strip temp directory prefix from file path for SARIF output
        relative_file_path = extract_relative_path(file_path) if file_path else "unknown_file"
        
        sarif_result = {
            "ruleId": finding.get("id", "AIK_AI_unknown"),
            "message": {
                "text": finding.get("reason", "Unknown issue")
            },
            "locations": [
                {
                    "physicalLocation": {
                        "region": {
                            "endLine": finding.get("startLine", 1),
                            "endColumn": finding.get("endColumn", 1),
                            "startLine": finding.get("startLine", 1),
                            "snippet": { 
                                "text": finding.get("snippet", "")
                            },
                            "startColumn": finding.get("startColumn", 1)
                        },
                        "artifactLocation": {
                            "uri": relative_file_path,
                            "uriBaseId": "%SRCROOT%"
                        }
                    }
                }
            ],
            "properties": {
                "tags": ["ai-generated", "code-quality"]
            },
            "fingerprints": {
                "matchBasedId/v1": generate_fingerprint(finding)
            }
        }
        sarif_results["runs"][0]["results"].append(sarif_result)
    
    return sarif_results


def run(rules_path: str, working_directory: str) -> Dict[str, Any]:
    """
    Run PR analysis on all files in the working directory and return SARIF results.
    
    Args:
        rules_path: Path to the rules directory (currently not used as rules are hardcoded)
        working_directory: Path to the directory containing files to analyze
    
    Returns:
        SARIF formatted results from all analyzed files
    """
    try:
        log_info(f"Starting PR analysis in directory: {working_directory}")
        log_info(f"Rules path: {rules_path}")
        
        if not os.path.exists(working_directory):
            log_error(f"Working directory does not exist: {working_directory}")
            return wrap_into_sarif(sarif_results, None)
        
        if not os.path.isdir(working_directory):
            log_error(f"Working directory is not a directory: {working_directory}")
            return wrap_into_sarif(sarif_results, None)
        
        # Get all files in the working directory
        all_files = []
        for root, dirs, files in os.walk(working_directory):
            for file in files:
                file_path = os.path.join(root, file)
                all_files.append(file_path)
                            
        log_info(f"Found {len(all_files)} files to analyze")
        
        # Group files into old/new pairs for analysis
        file_pairs = group_files_into_pairs(all_files)
        
        # Initialize SARIF structure
        sarif_results = {
            "$schema": "https://schemastore.azurewebsites.net/schemas/json/sarif-2.1.0-rtm.5.json",
            "version": "2.1.0",
            "runs": [
                {
                    "tool": {
                        "driver": {
                            "name": "ai-scanner",
                            "version": "1.0.0",
                            "informationUri": "https://github.com/aikido-security/lambda-sast",
                            "rules": []
                        }
                    },
                    "results": []
                }
            ]
        }
        
        for old_file_path, new_file_path in file_pairs:
            try:
                # Read the new file content
                with open(new_file_path, 'r', encoding='utf-8') as f:
                    new_content = f.read()
                
                # Read the old file content if it exists
                old_content = ""
                if old_file_path and os.path.exists(old_file_path):
                    with open(old_file_path, 'r', encoding='utf-8') as f:
                        old_content = f.read()
                
                # Use the new file path for analysis (this is what gets reported in findings)
                analysis_file_path = new_file_path
                
                # Analyze the file
                findings = analyze_pr(analysis_file_path, old_content, new_content)
                if findings:
                    log_info(f"Found {len(findings)} issues in {analysis_file_path}")
                    sarif_results = wrap_into_sarif(findings, analysis_file_path, sarif_results)                
                else:
                    log_info(f"No issues found in {analysis_file_path}")                    
                
            except Exception as e:
                log_error(f"Error processing file pair ({old_file_path}, {new_file_path}): {str(e)}")
                continue
        
        log_info(f"Analysis complete. Total findings: {len(sarif_results['runs'][0]['results'])}")
        return sarif_results
        
    except Exception as e:
        log_error(f"Error in run function: {str(e)}")
        return [] 

