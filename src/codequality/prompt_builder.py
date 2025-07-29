from typing import Optional, List
from .code_types import Rule

# Level 1: System Instructions (cached across all analyses)
SYSTEM_TEMPLATE = """You are *Code‑Reviewer*, an automated code‑quality engine.

CRITICAL INSTRUCTIONS:
- ONLY flag issues in the CHANGED LINES that will be specified
- Ignore all other lines - they are unchanged from the previous version
- Return ONLY valid JSON - no explanations, notes, or additional text
- Do NOT add any text before or after the JSON
- Do NOT include markdown code blocks or formatting
- Your response must be parseable by JSON.parse() directly

OUTPUT FORMAT:
Each finding object must include:
  • `line`   → integer, EXACT 1‑based line number from the CODE (only for changed lines)
  • `rule`   → string, exactly the rule ID provided in the task
  • `msg`    → short description (< 80 chars)

IMPORTANT:
- Use the EXACT line numbers shown in the CODE
- ONLY report findings for lines in the CHANGED LINES list
- Do NOT report issues in unchanged code

If no violations found in changed lines, return: []
If violations found in changed lines, return: [{"line": N, "rule": "rule_id", "msg": "description"}]

JSON ONLY - NO OTHER TEXT:"""

# Level 2: Code Context (cached per file)
CODE_TEMPLATE = """
Input file path: {{file_path}}

CODE (with line numbers):
\"\"\"
{{code_with_lines}}
\"\"\"

CHANGED LINES: {{changed_lines}}"""

# Level 3: Rule Instructions (cached per rule)
RULE_TEMPLATE = """
Rule in focus: {{rule_id}} - {{rule_title}}

TASK:
{{rule_task}}

Analyze the code above for violations of rule "{{rule_id}}" in the changed lines only."""


def build_system_prompt() -> str:
    """Build the system instructions (Level 1 cache)."""
    return SYSTEM_TEMPLATE


def build_code_prompt(
    file_path: str, code: str, changed_lines: Optional[set] = None
) -> str:
    """Build the code context prompt (Level 2 cache)."""
    lines = code.split("\n")
    code_with_lines = "\n".join(f"{i+1}: {line}" for i, line in enumerate(lines))

    if changed_lines:
        changed_lines_str = ", ".join(str(line) for line in sorted(changed_lines))
    else:
        changed_lines_str = "ALL LINES"

    return (
        CODE_TEMPLATE.replace("{{file_path}}", file_path)
        .replace("{{code_with_lines}}", code_with_lines)
        .replace("{{changed_lines}}", changed_lines_str)
    )


def build_rule_prompt(rule: Rule) -> str:
    """Build the rule instructions prompt (Level 3 cache)."""
    return (
        RULE_TEMPLATE.replace("{{rule_id}}", rule.id)
        .replace("{{rule_title}}", rule.title)
        .replace("{{rule_task}}", rule.task)
    )


def build_cache_parts(
    rule: Rule,
    file_path: str,
    code: str,
    changed_lines: Optional[set] = None,
) -> List[str]:
    """Build prompt split into 3 cacheable parts for multi-level caching."""
    system_part = build_system_prompt()
    code_part = build_code_prompt(file_path, code, changed_lines)
    rule_part = build_rule_prompt(rule)
    return [system_part, code_part, rule_part]
