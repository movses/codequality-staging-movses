from typing import Optional, Tuple
from .code_types import Rule

# Cacheable template (static instructions)
CACHEABLE_TEMPLATE = """You are *Code‑Reviewer*, an automated code‑quality engine.
Rule in focus: {{rule_id}} - {{rule_title}}

TASK:
{{rule_task}}

CRITICAL INSTRUCTIONS:
- ONLY flag issues in the CHANGED LINES listed in the dynamic content
- Ignore all other lines - they are unchanged from the previous version
- Return ONLY valid JSON - no explanations, notes, or additional text
- Do NOT add any text before or after the JSON
- Do NOT include markdown code blocks or formatting
- Your response must be parseable by JSON.parse() directly

OUTPUT FORMAT:
Each finding object must include:
  • `line`   → integer, EXACT 1‑based line number from the CODE (only for changed lines)
  • `rule`   → string, exactly "{{rule_id}}"
  • `msg`    → short description (< 80 chars)

IMPORTANT:
- Use the EXACT line numbers shown in the CODE
- ONLY report findings for lines in the CHANGED LINES list
- Do NOT report issues in unchanged code

If no violations found in changed lines, return: []
If violations found in changed lines, return: [{"line": N, "rule": "{{rule_id}}", "msg": "description"}]

JSON ONLY - NO OTHER TEXT:"""

# Dynamic template (file-specific content)
DYNAMIC_TEMPLATE = """
Input file path: {{file_path}}

CODE (with line numbers):
\"\"\"
{{code_with_lines}}
\"\"\"

CHANGED LINES: {{changed_lines}}"""


def build_cacheable_prompt(rule: Rule) -> str:
    """Build the cacheable (static) part of the prompt."""
    return (
        CACHEABLE_TEMPLATE.replace("{{rule_id}}", rule.id)
        .replace("{{rule_title}}", rule.title)
        .replace("{{rule_task}}", rule.task)
    )


def build_dynamic_prompt(
    file_path: str,
    code: str,
    changed_lines: Optional[set] = None,
) -> str:
    """Build the dynamic (file-specific) part of the prompt."""
    lines = code.split("\n")
    code_with_lines = "\n".join(f"{i+1}: {line}" for i, line in enumerate(lines))

    if changed_lines:
        changed_lines_str = ", ".join(str(line) for line in sorted(changed_lines))
    else:
        changed_lines_str = "ALL LINES"

    return (
        DYNAMIC_TEMPLATE.replace("{{file_path}}", file_path)
        .replace("{{code_with_lines}}", code_with_lines)
        .replace("{{changed_lines}}", changed_lines_str)
    )


def build_prompt_parts(
    rule: Rule,
    file_path: str,
    code: str,
    old_code: Optional[str] = None,
    changed_lines: Optional[set] = None,
) -> Tuple[str, str]:
    """Build prompt split into cacheable and dynamic parts."""
    cacheable = build_cacheable_prompt(rule)
    dynamic = build_dynamic_prompt(file_path, code, changed_lines)
    return cacheable, dynamic


def build_prompt(
    rule: Rule,
    file_path: str,
    code: str,
    old_code: Optional[str] = None,
    changed_lines: Optional[set] = None,
) -> str:
    """Build a prompt for code analysis from a rule and code (legacy method)."""
    cacheable, dynamic = build_prompt_parts(
        rule, file_path, code, old_code, changed_lines
    )
    return cacheable + dynamic
