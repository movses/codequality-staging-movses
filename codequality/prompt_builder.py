"""
Prompt template builder for LLM requests.
"""

from .types import Rule

PROMPT_TEMPLATE = """You are *Code‑Reviewer*, an automated code‑quality engine.
Rule in focus: {{rule_id}} - {{rule_title}}
Input file path: {{file_path}}
Input code:
\"\"\"
{{code}}
\"\"\"
TASK:
{{rule_task}}

CRITICAL OUTPUT INSTRUCTIONS:
- Return ONLY valid JSON - no explanations, notes, or additional text
- Do NOT add any text before or after the JSON
- Do NOT include markdown code blocks or formatting
- Your response must be parseable by JSON.parse() directly

OUTPUT FORMAT:
Each finding object must include:
  • `line`   → integer, 1‑based line number of the finding (use 1 if whole‑file)
  • `rule`   → string, exactly "{{rule_id}}"
  • `msg`    → short description (< 80 chars)

If no violations found, return: []
If violations found, return: [{"line": N, "rule": "{{rule_id}}", "msg": "description"}]

JSON ONLY - NO OTHER TEXT:"""


def build_prompt(rule: Rule, file_path: str, code: str) -> str:
    """Build a prompt for code analysis from a rule and code."""
    return PROMPT_TEMPLATE.replace('{{rule_id}}', rule.id) \
                          .replace('{{rule_title}}', rule.title) \
                          .replace('{{file_path}}', file_path) \
                          .replace('{{code}}', code) \
                          .replace('{{rule_task}}', rule.task) 