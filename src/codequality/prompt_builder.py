from typing import Optional, List
from pathlib import Path
from .code_types import Rule


def _load_template(template_name: str) -> str:
    """Load a prompt template from file."""
    # Validate template name to prevent path traversal
    allowed_templates = {
        "system_template", "code_template", "rule_template", "batch_rule_template"
    }
    if template_name not in allowed_templates:
        raise ValueError(f"Invalid template name: {template_name}")

    template_path = Path(__file__).parent / "prompts" / f"{template_name}.txt"

    # Ensure the resolved path is still within our prompts directory
    prompts_dir = Path(__file__).parent / "prompts"
    if not template_path.resolve().is_relative_to(prompts_dir.resolve()):
        raise ValueError(f"Template path outside allowed directory: {template_path}")

    # Security: Path is validated above and constrained to prompts directory
    with open(template_path, 'r', encoding='utf-8') as f:  # nosec B101
        return f.read()


# Load templates from files
SYSTEM_TEMPLATE = _load_template("system_template")
CODE_TEMPLATE = _load_template("code_template")
RULE_TEMPLATE = _load_template("rule_template")
BATCH_RULE_TEMPLATE = _load_template("batch_rule_template")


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
