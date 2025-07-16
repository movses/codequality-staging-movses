import json
import difflib
import sys
import os
from typing import List, Dict, Any, Set
from .analyzer import analyze_file
from .code_types import CodequalityFinding, AnalysisResult, Finding


def log_info(message: str):
    print(f"[INFO] {message}", file=sys.stderr)


def log_error(message: str):
    print(f"[ERROR] {message}", file=sys.stderr)


def get_changed_lines(old_content: str, new_content: str) -> Set[int]:
    """Get line numbers that changed between old and new content."""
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
    """Analyze PR changes and return findings."""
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
        log_info(f"Changed lines: {sorted(changed_lines) if changed_lines else 'none'}")
        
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