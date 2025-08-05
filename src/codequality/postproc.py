from collections import defaultdict
from typing import Any, Dict, List


def _get_finding_priority(finding: Dict[str, Any]) -> int:
    """Get the priority value of a finding (1-10, where 10 is highest priority)."""
    return finding.get("priority", 1)


def deduplicate_findings_by_line(findings: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Filter function that combines findings with the same startLine.

    Logic:
    1. If there are high priority rules (priority > 5), take the highest priority rule and drop others
    2. If there are no high priority rules, take the highest priority rule among remaining
    """
    if not findings:
        return findings

    # Group findings by startLine
    grouped_findings = defaultdict(list)

    for finding in findings:
        start_line = finding.get("startLine")
        grouped_findings[start_line].append(finding)

    result = []

    for start_line, line_findings in grouped_findings.items():
        if len(line_findings) == 1:
            # Only one finding for this line, keep it
            result.append(line_findings[0])
        else:
            # Multiple findings for this line, apply filtering logic
            # Find the highest priority value
            max_priority = max(_get_finding_priority(f) for f in line_findings)

            # Get all findings with the highest priority and take the first one
            highest_priority_findings = [f for f in line_findings if _get_finding_priority(f) == max_priority]
            result.append(highest_priority_findings[0])

    return result
