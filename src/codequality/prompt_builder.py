from typing import Optional, List
from pathlib import Path
from .code_types import Rule


def _load_template(template_name: str) -> str:
    """Load a prompt template from file."""
    # Validate template name to prevent path traversal
    allowed_templates = {
        "system_template",
        "code_template",
        "rule_template",
        "batch_rule_template",
        "explanation_template",
    }
    if template_name not in allowed_templates:
        raise ValueError(f"Invalid template name: {template_name}")

    template_path = Path(__file__).parent / "prompts" / f"{template_name}.txt"
    return template_path.read_text(encoding="utf-8")


# Load templates from files
SYSTEM_TEMPLATE = _load_template("system_template")
CODE_TEMPLATE = _load_template("code_template")
RULE_TEMPLATE = _load_template("rule_template")
BATCH_RULE_TEMPLATE = _load_template("batch_rule_template")
EXPLANATION_TEMPLATE = _load_template("explanation_template")


def build_system_prompt() -> str:
    """Build the system instructions (Level 1 cache)."""
    return SYSTEM_TEMPLATE


def build_code_prompt(
    file_path: str,
    code: str,
    changed_lines: Optional[set] = None,
    diff: Optional[str] = None,
) -> str:
    """Build the code context prompt (Level 2 cache)."""
    lines = code.split("\n")
    code_with_lines = "\n".join(f"{i+1}: {line}" for i, line in enumerate(lines))

    if changed_lines:
        changed_lines_str = ", ".join(str(line) for line in sorted(changed_lines))
    else:
        changed_lines_str = "ALL LINES"

    diff_str = diff if diff else "No diff available"

    # Use a dictionary for cleaner substitution
    replacements = {
        "{{file_path}}": file_path,
        "{{code_with_lines}}": code_with_lines,
        "{{changed_lines}}": changed_lines_str,
        "{{diff}}": diff_str,
    }

    result = CODE_TEMPLATE
    for placeholder, value in replacements.items():
        result = result.replace(placeholder, value)

    return result


def build_rule_prompt(rule: Rule) -> str:
    """Build the rule instructions prompt (Level 3 cache)."""
    replacements = {
        "{{rule_id}}": rule.id,
        "{{rule_title}}": rule.title,
        "{{rule_task}}": rule.task,
    }

    result = RULE_TEMPLATE
    for placeholder, value in replacements.items():
        result = result.replace(placeholder, value)

    return result


def build_batch_rule_prompt(rules: List[Rule]) -> str:
    """Build the batch rule instructions prompt for multiple rules."""
    rule_descriptions = []
    for rule in rules:
        rule_descriptions.append(f"- {rule.id}: {rule.title}\n  Task: {rule.task}")

    rule_list = "\n\n".join(rule_descriptions)

    replacements = {
        "{{rule_list}}": rule_list,
    }

    result = BATCH_RULE_TEMPLATE
    for placeholder, value in replacements.items():
        result = result.replace(placeholder, value)

    return result


def build_cache_parts(
    rule: Rule,
    file_path: str,
    code: str,
    changed_lines: Optional[set] = None,
    diff: Optional[str] = None,
) -> List[str]:
    """Build prompt split into 3 cacheable parts for multi-level caching."""
    system_part = build_system_prompt()
    code_part = build_code_prompt(file_path, code, changed_lines, diff)
    rule_part = build_rule_prompt(rule)
    return [system_part, code_part, rule_part]


def build_explanation_cache_parts(
    rule: Rule,
    line_number: int,
    basic_issue: str,
    code: str
) -> List[str]:
    """Build explanation prompt split into 3 cacheable parts."""
    # Part 1: Template structure (highly cacheable)
    template_part = EXPLANATION_TEMPLATE.split("{file_content}")[0]
    
    # Part 2: Rule and violation context (cacheable per rule+line+issue combination) 
    context_part = template_part.format(
        rule_id=rule.id,
        line_number=line_number,
        basic_issue=basic_issue
    )
    
    # Part 3: File content (least cacheable, changes with each file)
    file_part = f"\n\nCOMPLETE FILE CONTEXT:\n{code}\n\nExplain why this violation is problematic for code quality:"
    
    return [context_part, file_part]


def build_batch_cache_parts(
    rules: List[Rule],
    file_path: str,
    code: str,
    changed_lines: Optional[set] = None,
    diff: Optional[str] = None,
) -> List[str]:
    """Build prompt split into 3 cacheable parts for batch rule analysis."""
    system_part = build_system_prompt()
    code_part = build_code_prompt(file_path, code, changed_lines, diff)
    batch_rule_part = build_batch_rule_prompt(rules)
    return [system_part, code_part, batch_rule_part]
