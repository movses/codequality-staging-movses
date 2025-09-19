"""Utility functions for code quality analysis optimization."""

import difflib
from typing import List, Dict, Any, TypedDict, Optional, Set

from .code_types import Rule, LLMResponse


class LLMFinding(TypedDict):
    """Structure of a finding returned by the LLM."""

    line: int
    rule: str
    msg: str
    violation: bool
    reasoning: Optional[str]
    confidence: Optional[float]


def estimate_tokens(text: str) -> int:
    """Estimate Claude tokens using 4:1 character ratio."""
    return max(1, len(text) // 4) if text else 0


def should_batch_rules(rules: List[Rule]) -> bool:
    """Batch if 3+ simple rules."""
    return len(rules) >= 3 and all(r.complexity == "simple" for r in rules)


def create_optimal_batches(rules: List[Rule]) -> List[List[Rule]]:
    """Split rules into batches of ~5 rules each."""
    if not should_batch_rules(rules):
        return [[rule] for rule in rules]

    # Simple batching: group by 5s
    batches = []
    for i in range(0, len(rules), 5):
        batches.append(rules[i : i + 5])

    return batches


def parse_llm_response(
    content: str, confidence_threshold: float = 0.7
) -> List[LLMFinding]:
    """Extract JSON findings from LLM response."""
    if not content:
        return []

    content = content.strip()

    # Find JSON array bounds
    if content.startswith("[") and "]" in content:
        bracket_count = 0
        for i, char in enumerate(content):
            if char == "[":
                bracket_count += 1
            elif char == "]":
                bracket_count -= 1
                if bracket_count == 0:
                    content = content[: i + 1]
                    break

    try:
        import json

        findings_data = json.loads(content)
        if not isinstance(findings_data, list):
            return []

        # Validate findings structure
        valid_findings = []
        for f in findings_data:
            if (
                isinstance(f, dict)
                and isinstance(f.get("line"), int)
                and isinstance(f.get("rule"), str)
                and isinstance(f.get("msg"), str)
            ):
                # Only include findings where violation is explicitly true
                if f.get("violation") is True:
                    # Apply confidence threshold if confidence is provided
                    confidence = f.get("confidence")
                    if confidence is not None:
                        if (
                            isinstance(confidence, (int, float))
                            and confidence >= confidence_threshold
                        ):
                            valid_findings.append(f)
                    else:
                        # No confidence provided, keep finding (backward compatibility)
                        valid_findings.append(f)

        return valid_findings
    except (json.JSONDecodeError, ValueError):
        return []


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
        if tag in ("replace", "insert"):
            for line_num in range(j1 + 1, j2 + 1):
                changed_lines.add(line_num)

    return changed_lines


def analyze_cache_performance(response: LLMResponse) -> Dict[str, Any]:
    """Analyze cache performance from LLM response."""
    if not response.usage:
        return {"cache_hit": False, "cache_efficiency": 0.0}

    cache_read = response.usage.get("cacheReadInputTokens", 0)
    cache_write = response.usage.get("cacheWriteInputTokens", 0)
    total_input = response.usage.get("inputTokens", 0)

    return {
        "cache_hit": cache_read > 0,
        "cache_read_tokens": cache_read,
        "cache_write_tokens": cache_write,
        "total_input_tokens": total_input,
        "cache_efficiency": cache_read / total_input if total_input > 0 else 0.0,
    }
