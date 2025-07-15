"""
Code quality rules definitions.
"""

from typing import Dict, List, Optional
from .code_types import Rule

RULES: Dict[str, Rule] = {
    'no-comments': Rule(
        id='no-comments',
        title='File should contain explanatory comments',
        task='If the file contains **zero** comments (`//`, `/* */`, `#`, docstring), emit one finding at line 1 with msg "File has no explanatory comments".',
        enabled=True
    ),
    
    'deep-indentation': Rule(
        id='deep-indentation',
        title='Avoid deep nesting levels',
        task='Compute maximum logical nesting depth (count { }, if/for/while/try etc.). If depth > 4, emit one finding at the line where the deepest level starts. Message: "Indentation exceeds 4 levels – consider extraction".',
        enabled=True
    ),
    
    'intentful-names': Rule(
        id='intentful-names',
        title='Use meaningful function and class names',
        task='Identify function or class declarations whose identifier length < 3 **or** matches generic verbs (`handle|do|process|get|set`). Emit one finding per offending declaration with line of the identifier. Message: "Name too short or non‑intentful".',
        enabled=True
    ),
    
    'giant-file': Rule(
        id='giant-file',
        title='Avoid overly large files',
        task='If total lines > 800 **and** file defines > 5 functions/methods, emit finding at line 1. Skip if ≥95 % lines are constants/JSON‑like literals. Message: "Giant multi‑logic file: split recommended".',
        enabled=True
    ),
    
    'long-line': Rule(
        id='long-line',
        title='Keep lines under 120 characters',
        task='For each line whose length > 120 Unicode codepoints, emit a finding on that line. Message: "Line >120 chars – wrap or split".',
        enabled=True
    ),
    
    'assign-in-condition': Rule(
        id='assign-in-condition',
        title='Avoid assignments in conditions',
        task='Scan conditions of if/while/for; if an assignment operator (`=` or `:=`) appears that is **not** part of `==`, `===`, `!=`, `<=`, `>=`, flag it. One finding per offending condition at its opening parenthesis line. Message: "Assignment inside condition – possible bug".',
        enabled=True
    ),
    
    'ultra-short-var': Rule(
        id='ultra-short-var',
        title='Use descriptive variable names',
        task='Flag variable names ≤2 characters **unless** they are loop counters (i, j, k) or math variables (x, y). One finding per declaration line. Message: "Variable name too short".',
        enabled=True
    ),
    
    'empty-catch': Rule(
        id='empty-catch',
        title='Handle errors in catch blocks',
        task='Identify `catch` blocks whose body is empty or only comments. Emit finding at the line containing the `catch` keyword. Message: "Empty catch block – silently swallowing errors".',
        enabled=True
    ),
    
    'long-function': Rule(
        id='long-function',
        title='Keep functions concise',
        task='For each function/method: if body lines > 60 **or** number of unique local variables > 10, emit finding at declaration line. Message: "Function too long/complex – extract helpers".',
        enabled=True
    ),
    
    'single-responsibility': Rule(
        id='single-responsibility',
        title='Classes should have single responsibility',
        task='Flag classes containing methods that touch ≥3 concern areas: • DB (save/find/query) • HTTP (get/post/handle) • UI/logging/email. Heuristic: look for method names from ≥3 distinct keyword groups. Emit one finding at class declaration line. Message: "Class violates single responsibility".',
        enabled=True
    ),
    
    'overlapping-index': Rule(
        id='overlapping-index',
        title='Avoid redundant database indexes',
        task='Given SQL CREATE INDEX statements, if columns of index A are a left‑prefix of index B on same table, flag A. One finding per redundant index line. Message: "Redundant index overlaps composite index".',
        enabled=True
    ),
    
    'fail-fast': Rule(
        id='fail-fast',
        title='Place guard clauses at function start',
        task='Within each function, check parameter null/undefined/assert statements. If first such guard appears after the first 10 lines, emit finding at that guard line. Message: "Fail‑fast guard should be at top".',
        enabled=True
    )
}


def get_enabled_rules() -> List[Rule]:
    """Get all enabled rules."""
    return [rule for rule in RULES.values() if rule.enabled]


def get_rule_by_id(rule_id: str) -> Optional[Rule]:
    """Get a rule by its ID."""
    return RULES.get(rule_id) 