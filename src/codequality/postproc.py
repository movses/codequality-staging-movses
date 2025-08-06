from collections import defaultdict
from typing import Any, Dict, List


def _get_finding_priority(finding: Dict[str, Any]) -> int:
    """Get the priority value of a finding (1-10, where 10 is highest priority)."""
    priority = finding.get("priority", 1)
    return priority if priority is not None else 1


def deduplicate_findings_by_line(findings: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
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


def _group_findings_by_proximity(findings: List[Dict[str, Any]], max_gap: int = 3) -> List[List[Dict[str, Any]]]:
    """Group findings by proximity within max_gap lines."""
    if not findings:
        return []

    # Sort findings by startLine
    sorted_findings = sorted(findings, key=lambda f: f.get("startLine", 0))
    groups = []
    current_group = [sorted_findings[0]]

    for i in range(1, len(sorted_findings)):
        current_finding = sorted_findings[i]
        prev_finding = sorted_findings[i - 1]

        current_line = current_finding.get("startLine", 0)
        prev_line = prev_finding.get("startLine", 0)

        if current_line - prev_line <= max_gap:
            current_group.append(current_finding)
        else:
            groups.append(current_group)
            current_group = [current_finding]

    groups.append(current_group)
    return groups


def _select_finding_by_strategy(findings: List[Dict[str, Any]], strategy: str = "first") -> Dict[str, Any]:
    """Select a finding from a group based on the given strategy."""
    if not findings:
        raise ValueError("Cannot select from empty findings list")

    if strategy == "first":
        return findings[0]
    elif strategy == "last":
        return findings[-1]
    elif strategy == "middle":
        return findings[len(findings) // 2]
    else:
        raise ValueError(f"Unknown strategy: {strategy}")


def _apply_priority_consolidation_rules(
    group_findings: List[Dict[str, Any]],
    priority_threshold: int = 8,
    keep_line_strategy: str = "middle"
) -> Dict[str, Any]:
    """Apply priority-based rules to select which finding to keep in a group."""
    max_priority = max(_get_finding_priority(f) for f in group_findings)

    # Rule 1: All low priority (< threshold)
    if max_priority < priority_threshold:
        return _select_finding_by_strategy(group_findings, keep_line_strategy)

    # Rules 2 & 3: Contains high priority (>= threshold)
    highest_priority_findings = [f for f in group_findings if _get_finding_priority(f) == max_priority]

    if len(highest_priority_findings) == 1:
        # Rule 2: Single highest priority
        return highest_priority_findings[0]
    else:
        # Rule 3: Multiple equal highest priorities, keep middle one
        return _select_finding_by_strategy(highest_priority_findings, "middle")


def consolidate_pr_comments(
    findings: List[Dict[str, Any]],
    max_gap: int = 3,
    priority_threshold: int = 8,
    keep_line_strategy: str = "middle"
) -> List[Dict[str, Any]]:
    """
    Consolidate findings based on proximity and priority rules by dropping duplicates.

    Args:
        findings: List of findings, each with 'startLine', 'priority', 'message', etc.
        max_gap: Maximum line distance for grouping findings (default: 3)
        priority_threshold: Priority threshold for special handling (default: 8)
        keep_line_strategy: Strategy for low-priority groups - "first", "middle", or "last" (default: "middle")

    Returns:
        List of filtered findings with duplicates removed based on proximity and priority rules
    """
    # Handle edge cases
    if not findings:
        return []

    # Single finding case
    if len(findings) == 1:
        return findings

    # Group findings by proximity
    groups = _group_findings_by_proximity(findings, max_gap)

    result = []

    # Process each group
    for group_findings in groups:
        if len(group_findings) == 1:
            # Single finding in group, keep as is
            result.append(group_findings[0])
        else:
            # Multiple findings in group, apply consolidation rules
            kept_finding = _apply_priority_consolidation_rules(
                group_findings, priority_threshold, keep_line_strategy
            )

            # Just keep the selected finding as-is, drop the others
            result.append(kept_finding)

    return result


def deduplicate_findings_by_rule(findings: List[Dict[str, Any]], priority_threshold: int = 8) -> List[Dict[str, Any]]:
    """
    Ensure there is no more than one issue per rule ID for findings with priority below threshold.

    Only applies deduplication to findings with priority < threshold.
    High priority findings (>= threshold) are always kept regardless of rule ID.
    For low priority findings, keeps the first occurrence of each rule ID and drops subsequent duplicates.

    Args:
        findings: List of findings, each with 'id', 'priority', etc.
        priority_threshold: Priority threshold for deduplication (default: 8)

    Returns:
        List of findings with at most one low-priority finding per rule ID
    """
    if not findings:
        return findings

    seen_low_priority_rule_ids = set()
    result = []

    for finding in findings:
        rule_id = finding.get("id")
        priority = _get_finding_priority(finding)

        # Always keep high priority findings
        if priority >= priority_threshold:
            result.append(finding)
        else:
            # For low priority findings, deduplicate by rule ID
            if rule_id not in seen_low_priority_rule_ids:
                seen_low_priority_rule_ids.add(rule_id)
                result.append(finding)
            # Drop subsequent low priority findings with the same rule ID

    return result
