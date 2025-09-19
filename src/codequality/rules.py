import yaml
from pathlib import Path
from typing import Dict, List, Optional

from logger import logger as LOG

from .code_types import Rule


def _get_rules_directory() -> Path:
    """Get the rules_codequality directory path."""
    # Check if we're in a deployment environment (Lambda/Docker)
    deployment_path = Path("/var/lib/rules_codequality")
    if deployment_path.exists():
        return deployment_path

    # Otherwise, use the relative path from the project structure
    current_dir = Path(__file__).parent
    project_root = (
        current_dir.parent.parent
    )  # Go up two levels: codequality -> src -> project root
    rules_dir = project_root / "rules_codequality"
    return rules_dir


def _parse_yaml_rule(yaml_data: dict, file_path: str) -> Rule:
    """Parse a single rule from YAML data."""
    try:
        rule_data = yaml_data.get("rules", [{}])[0]

        rule_id = rule_data.get("id", "")
        title = rule_data.get(
            "title", rule_data.get("pattern", "")
        )  # Support both old and new format
        prompt = rule_data.get(
            "prompt", rule_data.get("message", "")
        )  # Support both old and new format

        if not rule_id:
            raise ValueError(f"Rule ID is required in {file_path}")

        if not title:
            raise ValueError(f"Title is required in {file_path}")

        if not prompt:
            raise ValueError(f"Prompt is required in {file_path}")

        complexity = rule_data.get("complexity", "simple")
        if complexity not in ["simple", "advanced"]:
            complexity = "simple"

        priority = rule_data.get("priority", 1)
        if not isinstance(priority, int) or priority < 1 or priority > 10:
            priority = 1

        confidence_threshold = rule_data.get("confidence_threshold", 0.7)
        if not isinstance(confidence_threshold, (int, float)) or confidence_threshold < 0.0 or confidence_threshold > 1.0:
            confidence_threshold = 0.7

        return Rule(
            id=rule_id, title=title, task=prompt, enabled=True, complexity=complexity, priority=priority, confidence_threshold=confidence_threshold
        )

    except (KeyError, IndexError, TypeError) as e:
        raise ValueError(f"Invalid rule format in {file_path}: {e}")


def _load_rules_from_directory() -> Dict[str, Rule]:
    """Load all rules from the rules_codequality directory."""
    rules_dir = _get_rules_directory()

    if not rules_dir.exists():
        LOG.warning(f"Rules directory {rules_dir} does not exist")
        return {}

    rules = {}

    # Process both .yaml and .yml files
    for pattern in ["*.yaml", "*.yml"]:
        for rule_file in rules_dir.glob(pattern):
            try:
                with open(rule_file, "r") as f:
                    yaml_data = yaml.safe_load(f)

                if not yaml_data:
                    LOG.warning(f"Empty YAML file {rule_file}")
                    continue

                rule = _parse_yaml_rule(yaml_data, str(rule_file))
                rules[rule.id] = rule

            except Exception as e:
                LOG.warning(f"Error loading rule from {rule_file}: {e}")
                continue

    return rules


# Cache rules at module level
_cached_rules = None


def get_rules() -> Dict[str, Rule]:
    """Get all rules with caching."""
    global _cached_rules

    if _cached_rules is None:
        _cached_rules = _load_rules_from_directory()

    return _cached_rules


def reload_rules():
    """Force reload of rules from files."""
    global _cached_rules
    _cached_rules = None
    return get_rules()


def get_enabled_rules() -> List[Rule]:
    """Get all enabled rules."""
    all_rules = get_rules()
    return [rule for rule in all_rules.values() if rule.enabled]


def get_rule_by_id(rule_id: str) -> Optional[Rule]:
    """Get a rule by its ID."""
    all_rules = get_rules()
    return all_rules.get(rule_id)


# For backward compatibility
RULES = get_rules()
