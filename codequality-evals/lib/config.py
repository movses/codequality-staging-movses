"""Single source of truth for rules and configuration."""

import os
import sys
import yaml
from pathlib import Path

# Configuration constants
MAX_CONCURRENCY = 10
DEFAULT_DATASETS_DIR = "dataset"
EVAL_RESULTS_DIR = "eval_results"


def get_all_rule_ids():
    """Get all rule IDs from the actual rules directory - single source of truth."""
    # Try to get rules from the actual rules directory
    rules_dir = Path(__file__).parent.parent.parent / "rules_codequality"

    if rules_dir.exists():
        # Load actual rule IDs from YAML file contents
        rule_ids = []
        for rule_file in rules_dir.glob("*.yaml"):
            try:
                with open(rule_file, 'r') as f:
                    content = yaml.safe_load(f)
                    
                # Extract rule IDs from the YAML content
                if 'rules' in content:
                    for rule in content['rules']:
                        if 'id' in rule:
                            rule_ids.append(rule['id'])
                            
            except Exception as e:
                # Fallback to filename-based ID if YAML parsing fails
                print(f"Warning: Could not parse {rule_file}: {e}. Using filename-based ID.")
                rule_name = rule_file.stem
                rule_id = f"AIK_AI_{rule_name}"
                rule_ids.append(rule_id)

        if rule_ids:
            return sorted(rule_ids)

    # Fallback: try to import from main codebase
    try:
        src_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "src"
        )
        sys.path.insert(0, src_path)
        from codequality.rules import get_rules

        return sorted(get_rules().keys())
    except ImportError:
        pass

    # Final fallback: hardcoded list (should rarely be used)
    return [
        "AIK_AI_cautious_break",
        "AIK_AI_comment_goal_not_what",
        "AIK_AI_deep_indentation",
        "AIK_AI_descriptive_names",
        "AIK_AI_discourage_inheritance",
        "AIK_AI_empty_catch",
        "AIK_AI_excess_anonymous_functions",
        "AIK_AI_giant_file",
        "AIK_AI_long_function",
        "AIK_AI_no_arg_reassignment",
        "AIK_AI_no_assignments_in_conditionals",
        "AIK_AI_no_comments",
        "AIK_AI_no_obvious_duplication",
        "AIK_AI_no_todo_fixme",
        "AIK_AI_one_class_per_file",
        "AIK_AI_overlapping_index",
        "AIK_AI_prefer_early_return",
        "AIK_AI_readable_lines_length",
        "AIK_AI_safe_regex",
        "AIK_AI_single_responsibility",
        "AIK_AI_unclear_function_purpose",
    ]


# Cache the rule list for performance
_CACHED_RULE_IDS = None


def get_cached_rule_ids():
    """Get rule IDs with caching for performance."""
    global _CACHED_RULE_IDS
    if _CACHED_RULE_IDS is None:
        _CACHED_RULE_IDS = get_all_rule_ids()
    return _CACHED_RULE_IDS
