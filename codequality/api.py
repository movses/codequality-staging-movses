"""
API endpoints for codequality analysis results.
"""

import json
import difflib
import sys
import os
from typing import List, Dict, Any, Set
from flask import Flask, request, jsonify
from .analyzer import analyze_file
from .code_types import CodequalityFinding, AnalysisResult, Finding

# Basic logging setup
def log_info(message: str):
    print(f"[INFO] {message}", file=sys.stderr)

def log_error(message: str):
    print(f"[ERROR] {message}", file=sys.stderr)

app = Flask(__name__)


def get_changed_lines(old_content: str, new_content: str) -> Set[int]:
    """
    Get the line numbers that have changed between old and new content.
    
    Args:
        old_content: Original file content
        new_content: New file content
        
    Returns:
        Set of line numbers (1-based) that have been added or modified
    """
    # Handle edge cases
    if not old_content and not new_content:
        return set()
    
    if not old_content:
        # All lines are new
        return set(range(1, len(new_content.splitlines()) + 1))
    
    if not new_content:
        # File was deleted - no lines to analyze
        return set()
    
    old_lines = old_content.splitlines()
    new_lines = new_content.splitlines()
    
    changed_lines = set()
    
    # Use SequenceMatcher for reliable diff calculation
    matcher = difflib.SequenceMatcher(None, old_lines, new_lines)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag in ('replace', 'insert'):
            # Lines j1 to j2 in new_content are changed/added
            for line_num in range(j1 + 1, j2 + 1):  # Convert to 1-based
                changed_lines.add(line_num)
    
    return changed_lines


def format_finding_for_api(finding: Finding, rule_id: str, file_content: str) -> CodequalityFinding:
    """Convert internal Finding to API-formatted CodequalityFinding."""
    lines = file_content.split('\n')
    
    # Get the snippet (actual code on startLine)
    snippet = ""
    if 1 <= finding.line <= len(lines):
        snippet = lines[finding.line - 1]
    
    # Calculate endColumn (length - 1 of the line)
    end_column = max(0, len(snippet) - 1) if snippet else 0
    
    return CodequalityFinding(
        id=rule_id,
        reason=finding.msg,  # LLM comment
        startLine=finding.line,
        startColumn=1,  # always 1 for now as per requirements
        endColumn=end_column,
        snippet=snippet
    )


@app.route('/analyze-pr', methods=['POST'])
def analyze_pr():
    """
    API endpoint for analyzing PR changes.
    
    Expected request body:
    {
        "file_path": "path/to/file.js",
        "old_content": "old file content",
        "new_content": "new file content"
    }
    
    Returns:
    [
        {
            "id": "rule-id",
            "reason": "LLM explanation of the issue",
            "startLine": 123,
            "startColumn": 1,
            "endColumn": 45,
            "snippet": "actual code line"
        }
    ]
    """
    try:
        log_info("PR analysis request received")
        data = request.get_json()
        
        if not data:
            log_error("No JSON data provided in request")
            return jsonify({"error": "No JSON data provided"}), 400
            
        file_path = data.get('file_path')
        old_content = data.get('old_content', '')
        new_content = data.get('new_content', '')
        
        if not file_path or not new_content:
            log_error(f"Missing required fields: file_path={bool(file_path)}, new_content={bool(new_content)}")
            return jsonify({"error": "file_path and new_content are required"}), 400
        
        MAX_FILE_SIZE = 50000  # 50KB limit 
        if len(new_content) > MAX_FILE_SIZE:
            log_error(f"File too large: {len(new_content)} chars > {MAX_FILE_SIZE}")
            return jsonify({"error": f"File too large. Maximum size is {MAX_FILE_SIZE} characters"}), 400
        
        if len(old_content) > MAX_FILE_SIZE:
            log_error(f"Old file too large: {len(old_content)} chars > {MAX_FILE_SIZE}")
            return jsonify({"error": f"Old file too large. Maximum size is {MAX_FILE_SIZE} characters"}), 400
        
        log_info(f"Analyzing file: {file_path}, old_content: {len(old_content)} chars, new_content: {len(new_content)} chars")
        
        # Calculate which lines have changed
        changed_lines = get_changed_lines(old_content, new_content)
        log_info(f"Changed lines: {sorted(changed_lines) if changed_lines else 'none'}")
        
        analysis_results = analyze_file(file_path, new_content, changed_lines=changed_lines)
        log_info(f"Analysis completed, got {len(analysis_results)} rule results")
        
        # Format findings for API and filter to only changed lines
        api_findings = []
        for result in analysis_results:
            if result.error:
                log_error(f"Analysis error for rule {result.rule_id}: {result.error}")
                continue
                
            for finding in result.findings:
                # Double-check that the finding is on a changed line
                if finding.line in changed_lines:
                    api_finding = format_finding_for_api(finding, result.rule_id, new_content)
                    api_findings.append({
                        "id": api_finding.id,
                        "reason": api_finding.reason,
                        "startLine": api_finding.startLine,
                        "startColumn": api_finding.startColumn,
                        "endColumn": api_finding.endColumn,
                        "snippet": api_finding.snippet
                    })
        
        log_info(f"Returning {len(api_findings)} findings")
        return jsonify(api_findings)
        
    except ValueError as e:
        log_error(f"Validation error in analyze_pr: {str(e)}")
        return jsonify({"error": f"Validation error: {str(e)}"}), 400
    except Exception as e:
        log_error(f"Unexpected error in analyze_pr: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({"status": "healthy", "service": "codequality-api"})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)