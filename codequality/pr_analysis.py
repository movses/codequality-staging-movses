import difflib
import sys
import os
import hashlib
from typing import List, Dict, Any, Set
from .analyzer import analyze_file
from .code_types import CodequalityFinding, AnalysisResult, Finding


def log_info(message: str):
    print(f"[INFO] {message}", file=sys.stderr)


def log_error(message: str):
    print(f"[ERROR] {message}", file=sys.stderr)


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




def wrap_into_sarif(ai_findings: List[Dict[str, Any]], file_path: str = None) -> Dict[str, Any]:
    """
    Convert AI findings from analyze_pr into SARIF format.
    
    Args:
        ai_findings: List of findings from analyze_pr function
        file_path: Optional file path to include in the SARIF output
    
    Returns:
        Dictionary containing SARIF formatted results
    """
    # Initialize SARIF structure
    sarif_results = {
        "$schema": "https://schemastore.azurewebsites.net/schemas/json/sarif-2.1.0-rtm.5.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": "AIKido Code Quality Analyzer",
                        "version": "1.0.0",
                        "informationUri": "https://github.com/aikido-security/lambda-sast",
                        "rules": []
                    }
                },
                "results": []
            }
        ]
    }
    
    # Convert each AI finding to SARIF result
    for finding in ai_findings:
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
                            "uri": file_path or "unknown_file",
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
            return wrap_into_sarif([], None)
        
        if not os.path.isdir(working_directory):
            log_error(f"Working directory is not a directory: {working_directory}")
            return wrap_into_sarif([], None)
        
        # Get all files in the working directory
        all_files = []
        for root, dirs, files in os.walk(working_directory):
            for file in files:
                file_path = os.path.join(root, file)
                # Skip hidden files and common non-code files
                if not file.startswith('.') and not file.endswith(('.log', '.tmp', '.cache')):
                    all_files.append(file_path)
        
        log_info(f"Found {len(all_files)} files to analyze")
        
        all_findings = []
        
        for file_path in all_files:
            try:
                # Read the current content of the file
                with open(file_path, 'r', encoding='utf-8') as f:
                    new_content = f.read()
                
                # For now, we'll treat all files as new files (no old content)
                # In a real PR scenario, you would compare with the previous version
                old_content = ""
                
                # Analyze the file
                findings = analyze_pr(file_path, old_content, new_content)
                if findings:
                    log_info(f"Found {len(findings)} issues in {file_path}")
                    sarif_results = wrap_into_sarif(findings, file_path)
                    all_findings.extend(sarif_results)
                else:
                    log_info(f"No issues found in {file_path}")                    
                
            except Exception as e:
                log_error(f"Error processing file {file_path}: {str(e)}")
                continue
        
        log_info(f"Analysis complete. Total findings: {len(all_findings)}")
        return all_findings
        
    except Exception as e:
        log_error(f"Error in run function: {str(e)}")
        return [] 

