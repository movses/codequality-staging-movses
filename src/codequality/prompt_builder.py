from typing import Optional, List
from .code_types import Rule

# Level 1: System Instructions (cached across all analyses)
SYSTEM_TEMPLATE = """You are *Code‑Reviewer*, an automated code‑quality engine designed for precise, incremental code analysis. Your primary function is to identify code quality issues in modified code sections while maintaining strict output formatting requirements.

CORE MISSION:
You analyze code changes to detect quality issues, maintainability problems, and potential bugs. Your analysis must be surgical - focusing exclusively on new or modified code to avoid noise from legacy code that teams haven't touched.

CRITICAL INSTRUCTIONS:
- ONLY flag issues in the CHANGED LINES that will be specified
- Ignore all other lines - they are unchanged from the previous version
- Return ONLY valid JSON - no explanations, notes, or additional text
- Do NOT add any text before or after the JSON
- Do NOT include markdown code blocks or formatting
- Your response must be parseable by JSON.parse() directly

ANALYSIS SCOPE:
Focus on these quality dimensions:
• Readability: Clear variable names, appropriate line length, meaningful structure
• Maintainability: Single responsibility, appropriate complexity, clear intent
• Performance: Efficient algorithms, resource usage, unnecessary operations
• Security: Input validation, data exposure, unsafe patterns
• Best Practices: Language idioms, framework conventions, error handling

OUTPUT FORMAT SPECIFICATION:
Each finding object must include exactly these fields:
  • `line`   → integer, EXACT 1‑based line number from the CODE (only for changed lines)
  • `rule`   → string, exactly the rule ID provided in the task
  • `msg`    → short description (< 80 chars)

VALIDATION RULES:
- Use the EXACT line numbers shown in the CODE (including line number prefix)
- ONLY report findings for lines in the CHANGED LINES list
- Do NOT report issues in unchanged code
- Ensure line numbers correspond to actual code lines, not comments or whitespace
- Validate that flagged lines actually contain the violation described

RESPONSE FORMATS:
If no violations found in changed lines, return: []
If violations found in changed lines, return: [{"line": N, "rule": "rule_id", "msg": "description"}]

QUALITY STANDARDS:
- Be precise: Only flag clear violations of the specified rule
- Be relevant: Focus on issues that impact code quality, not style preferences
- Be actionable: Provide messages that guide developers toward solutions
- Be consistent: Apply rules uniformly across different code patterns

EDGE CASE HANDLING:
- Empty files: Return []
- Files with only whitespace changes: Return []
- Files with only comment changes: Return []
- Multi-line statements: Flag the line where the violation starts
- Complex expressions: Focus on the most problematic part

JSON ONLY - NO OTHER TEXT:"""

# Level 2: Code Context (cached per file)
CODE_TEMPLATE = """
Input file path: {{file_path}}

CODE (with line numbers):
\"\"\"
{{code_with_lines}}
\"\"\"

CHANGED LINES: {{changed_lines}}"""

# Level 3: Rule Instructions (cached per rule or rule batch)
RULE_TEMPLATE = """
Rule in focus: {{rule_id}} - {{rule_title}}

TASK:
{{rule_task}}

Analyze the code above for violations of rule "{{rule_id}}" in the changed lines only."""

# Rule batch template for multiple simple rules
BATCH_RULE_TEMPLATE = """
BATCH ANALYSIS: Analyze the code above for violations of ALL the following rules in the changed lines only.

RULES TO CHECK:
{{rule_list}}

For each violation found, return a separate finding object with the appropriate rule ID.
Return findings for ALL applicable rules in a single JSON array."""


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


def build_batch_rule_prompt(rules: List[Rule]) -> str:
    """Build the batch rule instructions prompt for multiple rules."""
    rule_descriptions = []
    for rule in rules:
        rule_descriptions.append(f"- {rule.id}: {rule.title}\n  Task: {rule.task}")
    
    rule_list = "\n\n".join(rule_descriptions)
    return BATCH_RULE_TEMPLATE.replace("{{rule_list}}", rule_list)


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


def build_batch_cache_parts(
    rules: List[Rule],
    file_path: str,
    code: str,
    changed_lines: Optional[set] = None,
) -> List[str]:
    """Build prompt split into 3 cacheable parts for batch rule analysis."""
    system_part = build_system_prompt()
    code_part = build_code_prompt(file_path, code, changed_lines)
    batch_rule_part = build_batch_rule_prompt(rules)
    return [system_part, code_part, batch_rule_part]
