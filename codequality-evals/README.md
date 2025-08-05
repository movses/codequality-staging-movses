# Code Quality Evaluation System

This evaluation system tests the accuracy of AI-powered code quality rules using a flexible tag-based structure for test organization and filtering.

## Overview

The system evaluates 22+ code quality rules across 144 test cases with a tag-based flat structure that enables powerful filtering and organization. Tests are organized by rule type for human readability while maintaining flat loading for flexibility.

## Quick Start

```bash
# Run simple evaluation (fast, recommended)
python evaluate.py

# Run with LLM judge for detailed analysis
python evaluate.py --judge

# Test specific rule only
python evaluate.py --rule AIK_AI_no_comments

# Use tag-based filtering
python evaluate.py --tags "rule:AIK_AI_no_comments,complexity:basic"

# Filter by multiple criteria
python evaluate.py --tags "language:javascript,source:team-feedback"

# Visualize the results
python visualize.py
```

## Evaluation Modes

### Simple Mode (Default)
- **Fast**: Runs in seconds
- **Deterministic**: No external API calls
- **Free**: No LLM costs
- **Logic**: Checks if rule triggered matches `should_trigger` flag

```bash
python evaluate.py
```

### Judge Mode
- **Detailed**: LLM analyzes each finding
- **Explanations**: Rich feedback on why tests pass/fail
- **Thorough**: Validates line numbers and messages
- **Slower**: Requires API calls to Claude

```bash
python evaluate.py --judge
```

### Multi-Rule Mode
- **Real PR Testing**: Tests multiple rules simultaneously on realistic code changes
- **Comprehensive**: Validates system performance against "raw LLM" baseline
- **Rule Interactions**: Shows how multiple rules perform together
- **Detailed Breakdown**: Per-rule pass/fail status with explanations

```bash
python evaluate.py --test-type multi-rule
```

## Test Dataset

The evaluation uses a tag-based flat structure with logical organization:

```
datasets_flat/
├── rules/                          # Rule-specific tests
│   ├── AIK_AI_no_comments/
│   │   ├── test-133-no-comments-3.yaml
│   │   ├── test-134-no-comments-2.yaml
│   │   └── ... (5 more tests)
│   ├── AIK_AI_deep_indentation/
│   │   └── ... (7 tests)
│   └── ... (20 more rules)
├── system/                         # System behavior tests
│   ├── test-025-deep-indentation-unchanged-violation.yaml
│   └── ... (7 more tests)
└── other/                          # Multi-rule tests
    └── test-001-multi-rule-real-pr-example.yaml
```

**Key Features:**
- **Flat loading**: All tests are loaded recursively regardless of folder structure
- **Human-friendly organization**: Tests grouped by rule for easy navigation
- **Tag-based filtering**: Each test has comprehensive tags for flexible queries
- **Sequential numbering**: All test files numbered for consistent ordering

### Test Case Format

Each YAML test case uses comprehensive tagging:

```yaml
name: deep_indentation_python_pos1
description: Introduces 5-level nesting
should_trigger: true
language: python
tags:
- real-world-case
- edge-case
old_code: |
  def process(items):
      for item in items:
          handle(item)
new_code: |
  def process(items):
      for item in items:
          if item.active:
              for sub in item.subitems:
                  if sub.flag:
                      handle(sub)
notes: Introduces 5-level nesting exceeding threshold
test_type: single-rule
rules:
- AIK_AI_deep_indentation
categories:
- edge-case
complexity: intermediate
sources:
- synthetic
languages:
- python
- javascript
```

### Multi-Rule Test Format

Multi-rule tests evaluate multiple rules on the same code change:

```yaml
name: Real PR with Multiple Issues
description: Based on actual team feedback
language: javascript
tags: [real-world-case, multi-rule-test]
expected_rules:
  AIK_AI_readable_lines_length: true   # Should trigger
  AIK_AI_no_comments: true             # Should trigger  
  AIK_AI_no_obvious_duplication: true  # Should trigger
  AIK_AI_deep_indentation: false       # Should NOT trigger
  AIK_AI_single_responsibility: false  # Should NOT trigger
old_code: |
  // Original code before changes
new_code: |
  // Code after changes (complex example with multiple issues)
notes: Tests multiple rules simultaneously on realistic scenarios
```

## Code Quality Rules

The system dynamically loads all rules from the `rules_codequality/` directory. Current rules include:

- **AIK_AI_cautious_break** - Use break sparingly in inner loops
- **AIK_AI_comment_goal_not_what** - Comments should explain why, not what
- **AIK_AI_deep_indentation** - Avoid deep nesting levels (>4 levels)
- **AIK_AI_descriptive_names** - Use meaningful variable/function names
- **AIK_AI_discourage_inheritance** - Prefer composition over inheritance
- **AIK_AI_empty_catch** - Avoid empty catch blocks
- **AIK_AI_excess_anonymous_functions** - Limit anonymous function usage
- **AIK_AI_giant_file** - Keep files under reasonable size
- **AIK_AI_long_function** - Break down overly long functions
- **AIK_AI_no_arg_reassignment** - Don't reassign function parameters
- **AIK_AI_no_assignments_in_conditionals** - Avoid assignments in conditions
- **AIK_AI_no_comments** - Add comments for complex logic
- **AIK_AI_no_obvious_duplication** - Eliminate code duplication
- **AIK_AI_no_todo_fixme** - Clean up TODO/FIXME comments
- **AIK_AI_one_class_per_file** - Keep one class per file
- **AIK_AI_overlapping_index** - Avoid overlapping array indices
- **AIK_AI_prefer_early_return** - Use early returns and guard clauses
- **AIK_AI_readable_lines_length** - Keep lines at reasonable length
- **AIK_AI_safe_regex** - Use safe regex patterns
- **AIK_AI_single_responsibility** - Functions should have single purpose
- **AIK_AI_unclear_function_purpose** - Function purpose should be clear

*Note: Rule list is automatically loaded from the codebase, ensuring consistency.*

## Scripts

### evaluate.py
Main evaluation script supporting both simple and judge modes, with filtering options.

```bash
# Simple evaluation
python evaluate.py

# LLM judge evaluation
python evaluate.py --judge

# Test specific rule
python evaluate.py --rule AIK_AI_deep_indentation

# Tag-based filtering
python evaluate.py --tags "rule:AIK_AI_no_comments"                    # Single rule
python evaluate.py --tags "complexity:basic"                           # By complexity
python evaluate.py --tags "category:real-world-case,language:python"   # Multiple tags
python evaluate.py --tags "source:team-feedback"                       # By source

# Legacy filtering (still supported)
python evaluate.py --rule AIK_AI_no_comments                          # Single rule
python evaluate.py --test-type multi-rule                             # Multi-rule tests

# Help
python evaluate.py --help
```

**Test Types:**
- `rule-test`: Tests that validate rule logic (default)
- `system-test`: Tests that validate system behavior (like unchanged violations)
- `multi-rule`: Tests that validate multiple rules on real PR scenarios

### visualize.py
Terminal UI for viewing evaluation results with interactive navigation.

```bash
# View latest results
python visualize.py

# View specific result file
python visualize.py eval_results/evaluation_1234567890.json

# Or just pass the filename
python visualize.py evaluation_1234567890.json
```

The visualizer provides:
- Overall accuracy summary
- Per-rule performance breakdown
- Interactive navigation through failed tests
- Detailed test information (code diff, expected vs actual behavior)
- Rule-specific accuracy statistics

### validate_yaml.py
Validates YAML test case syntax and coverage (useful for development).

```bash
# Validate all YAML files
python validate_yaml.py

# Show test coverage analysis  
python validate_yaml.py --coverage
```

Checks for:
- Required fields (name, should_trigger, old_code, new_code)
- Valid YAML syntax
- Test balance per rule (positive vs negative tests)
- Missing or malformed test cases

## Results

Evaluation results are saved in JSON format:

```
eval_results/
├── evaluation_1234567890.json
├── evaluation_1234567891.json
└── ...
```

Each result file contains:
- Metadata (timestamp, execution time, evaluation method)
- Summary (overall accuracy, pass/fail counts)
- Per-rule accuracy breakdown
- Detailed test results with explanations

## Current Performance

- **Overall accuracy**: 92.9% (134/144 tests) 
- **Multi-rule scoring**: Each rule outcome in multi-rule tests counted separately
- **Perfect rules** (100%): 13 out of 22 rules
- **Good rules** (≥80%): 19 out of 22 rules
- **New rule**: AIK_AI_no_accidental_commits (83.3%) - catches debugging code

## Requirements

- Python 3.7+
- Dependencies from src/codequality  
- Either AWS Bedrock access or ANTHROPIC_API_KEY (only for judge mode)

## Environment Setup

1. Create `.env` file:
```bash
# Option 1: Use AWS Bedrock (preferred)
USE_BEDROCK=true
BEDROCK_MODEL_ID=claude-4-0-sonnet

# Option 2: Use Anthropic API directly
ANTHROPIC_API_KEY=your_api_key_here
```

2. Install dependencies:
```bash
pip install pyyaml python-dotenv anthropic boto3
```

The system automatically falls back from Bedrock to Anthropic API if credentials are unavailable.

## Development

### Adding New Test Cases

1. Create YAML file in appropriate rule directory
2. Include all required fields (name, should_trigger, old_code, new_code)
3. Run validation: `python validate_yaml.py`
4. Test evaluation: `python evaluate.py`

### Creating Multi-Rule Test Cases

Use the helper script to create tests from real PRs:

```bash
python create_multi_rule_test.py
```

This interactive script helps you:
1. Input old/new code from a real PR
2. Select which rules should/shouldn't trigger
3. Generate properly formatted YAML test case
4. Save to `datasets/multi-rule/` directory

### Debugging Failed Tests

1. Run with judge mode for detailed analysis:
   ```bash
   python evaluate.py --judge
   ```

2. Check specific test output in results JSON

3. Use visualize.py to explore failures interactively

## Architecture

The evaluation system uses a tag-based flat structure:

```
codequality-evals/
├── lib/                    # Shared library modules
│   ├── config.py          # Single source of truth for rules
│   └── utils.py           # Common utilities
├── evaluate.py            # Main evaluation with tag filtering
├── visualize.py           # Results visualization
├── validate_yaml.py       # YAML validation
└── datasets_flat/         # Flat tag-based test structure
    ├── rules/             # Rule-specific tests
    │   └── AIK_AI_*/      # Organized by rule
    ├── system/            # System behavior tests
    └── other/             # Multi-rule tests
```

**Key Features:**
- **Single Source of Truth**: All rule lists loaded from actual `rules_codequality/` directory
- **Modular Design**: Shared utilities eliminate code duplication
- **Multi-Rule Testing**: Test multiple rules on realistic PR scenarios
- **Clean Imports**: Centralized configuration and utilities

## Notes

- Simple mode is recommended for CI/CD and regular testing
- Use judge mode when debugging failures or improving rules
- Multi-rule mode tests real PR scenarios against "raw LLM" baseline
- The `should_trigger` flag in YAML files is the ground truth
- Test balance: ~60% positive tests, ~40% negative tests