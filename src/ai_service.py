"""
Simple AI Service module for scanning code for AI-related security issues.
This module provides a mock AI service that returns a single finding.
"""

from logger import logger as LOG


def get_ai_findings(working_dir):
    """
    Get AI findings for the given working directory.
    
    Args:
        working_dir: Path to the directory to scan
        
    Returns:
        List of findings with reason, line_number, line_length, and file_path
    """
    LOG.info("AI Service scanning directory: %s", working_dir)
    
    # Simple mock AI service response - returns a single finding
    findings = [
        {
            "reason": "The assignment user = getUserFromInput(input) is inside the if condition, which makes it harder to distinguish between an assignment (=) and a comparison (===) at a glance, leading to potential bugs or confusion",
            "line_number": 3,
            "line_length": 39,
            "file_path": "aikido_compare_endcommit/nested_assignment.ts",
            "snippet": "if (user = getUserFromInput(input)) {"
        }
    ]
    
    LOG.info("AI Service found %d potential issues", len(findings))
    return findings 