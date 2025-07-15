"""
Prompt template builder for LLM requests.
"""

from .code_types import Rule

PROMPT_TEMPLATE = """You are *Code‑Reviewer*, an automated code‑quality engine.
Rule in focus: {{rule_id}} - {{rule_title}}
Input file path: {{file_path}}

CODE (with line numbers):
\"\"\"
{{code_with_lines}}
\"\"\"

CHANGED LINES: {{changed_lines}}

TASK:
{{rule_task}}

CRITICAL INSTRUCTIONS:
- ONLY flag issues in the CHANGED LINES listed above
- Ignore all other lines - they are unchanged from the previous version
- Return ONLY valid JSON - no explanations, notes, or additional text
- Do NOT add any text before or after the JSON
- Do NOT include markdown code blocks or formatting
- Your response must be parseable by JSON.parse() directly

OUTPUT FORMAT:
Each finding object must include:
  • `line`   → integer, EXACT 1‑based line number from the CODE above (only for changed lines)
  • `rule`   → string, exactly "{{rule_id}}"
  • `msg`    → short description (< 80 chars)

IMPORTANT: 
- Use the EXACT line numbers shown in the CODE above
- ONLY report findings for lines in the CHANGED LINES list: {{changed_lines}}
- Do NOT report issues in unchanged code

If no violations found in changed lines, return: []
If violations found in changed lines, return: [{"line": N, "rule": "{{rule_id}}", "msg": "description"}]

JSON ONLY - NO OTHER TEXT:"""


def build_prompt(rule: Rule, file_path: str, code: str, old_code: str = None, changed_lines: set = None) -> str:
    """Build a prompt for code analysis from a rule and code."""
    # Add line numbers to the code
    lines = code.split('\n')
    code_with_lines = '\n'.join(f"{i+1}: {line}" for i, line in enumerate(lines))
    
    # Format changed lines as a comma-separated list
    if changed_lines:
        changed_lines_str = ', '.join(str(line) for line in sorted(changed_lines))
    else:
        changed_lines_str = 'ALL LINES'
    
    return PROMPT_TEMPLATE.replace('{{rule_id}}', rule.id) \
                          .replace('{{rule_title}}', rule.title) \
                          .replace('{{file_path}}', file_path) \
                          .replace('{{code_with_lines}}', code_with_lines) \
                          .replace('{{changed_lines}}', changed_lines_str) \
                          .replace('{{rule_task}}', rule.task) 