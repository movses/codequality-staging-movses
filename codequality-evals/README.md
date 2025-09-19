# Code Quality Evaluation System

This evaluation system tests the accuracy of AI-powered code quality rules using a flexible tag-based structure for test organization and filtering.

## Overview

The system evaluates 22+ code quality rules across 144 test cases with a tag-based flat structure that enables powerful filtering and organization. Tests are organized by rule type for human readability while maintaining flat loading for flexibility.

## Quick Start

```bash
# Build dataset from PR feedback (interactive UI)
./pr_feedback.py https://github.com/owner/repo/pull/123

# Run dataset evaluation (fast, recommended)
python evaluate.py

# Evaluate a live PR
python evaluate_pr.py https://github.com/owner/repo/pull/123

# Test specific rule only
python evaluate.py --rule AIK_AI_no_comments

# Use tag-based filtering
python evaluate.py --tags "rule:AIK_AI_no_comments,complexity:basic"

# Filter by multiple criteria
python evaluate.py --tags "language:javascript,source:team-feedback"

# Visualize the results
python visualize.py
```

## Main Tools

### pr_feedback.py - Dataset Builder 🎯
Interactive tool for building evaluation datasets from real PR feedback.

**Features:**
- Fetch PR comments using GitHub CLI
- Interactive checkbox UI for selecting multiple comments
- Associate comments with specific rules
- Set ground truth (should trigger or not)  
- Export as YAML dataset files compatible with evaluation system
- Test rules immediately to verify behavior

**Usage:**
```bash
./pr_feedback.py https://github.com/owner/repo/pull/123
./pr_feedback.py https://github.com/owner/repo/pull/123 --no-run
./pr_feedback.py https://github.com/owner/repo/pull/123 --output-dir my_cases
```

**Workflow:**
1. Select PR comments using interactive checkboxes
2. For each comment, choose the relevant rule
3. Set expected behavior (should trigger/not trigger/missing rule)
4. Tool automatically creates YAML files in `datasets/RULE_NAME/sample-N.yaml`
5. Optionally runs evaluation immediately to test

**Requirements:**
- GitHub CLI (`gh`) installed and authenticated  
- Python packages: `questionary`, `pyyaml`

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
# Analyze specific PR
python evaluate_pr.py https://github.com/owner/repo/pull/123

# Analyze PR with specific rules only
python evaluate_pr.py 990 --rules AIK_AI_long_function AIK_AI_deep_indentation

# Save results to file
python evaluate_pr.py 990 --output results.json
```

### Other Tools

- **visualize.py** - Interactive terminal UI for viewing evaluation results
- **validate_yaml.py** - Validates YAML test case syntax and coverage
- **export_markdown.py** - Export results to markdown format
- **gh_utils.py** - GitHub CLI utilities (used by other tools)

## Dataset Structure

Datasets are organized by rule with auto-incrementing sample numbers:

```
evaluation_cases/
├── datasets/
│   ├── AIK_AI_comment_goal_not_what/
│   │   ├── sample-1.yaml
│   │   ├── sample-2.yaml
│   │   └── sample-3.yaml
│   └── AIK_AI_deep_indentation/
│       ├── sample-1.yaml
│       └── sample-2.yaml
└── metadata/
    ├── AIK_AI_comment_goal_not_what_sample-1_metadata.json
    └── ...
```

### YAML Test Case Format

Each test case follows this structure (automatically generated by pr_feedback.py):

```yaml
name: AIK_AI_comment_goal_not_what
description: Comment parrots code; trigger. (from PR #1014)
should_trigger: true
supported_languages: [python]
language: python
old_code: |
  numbers = [1, 2, 3]
  total = sum(numbers)
new_code: |
  numbers = [1, 2, 3]
  # add the numbers together
  total = sum(numbers)
notes: Generated from PR comment by aikido-pr-checks[bot]. Comment: The 'if advanced_findings:' block creates...
```

## Workflow Example

### Building Datasets from PR Feedback

1. **Start with a PR that has code review comments:**
   ```bash
   ./pr_feedback.py https://github.com/AikidoSec/lambda-sast/pull/1014
   ```

2. **Interactive UI appears:**
   - See all PR comments with checkboxes
   - Use arrow keys to navigate, space to select multiple comments
   - Press enter to proceed

3. **For each selected comment:**
   - View full comment text and code diff with syntax highlighting
   - Select relevant rule from categorized list (with search)
   - Choose expected behavior:
     - ✅ Rule SHOULD trigger (real issue)
     - ❌ Rule should NOT trigger (false positive)  
     - 🔧 Rule is missing (should detect but doesn't)

4. **Automatic dataset creation:**
   - YAML files created in `evaluation_cases/datasets/RULE_NAME/`
   - Metadata saved for debugging
   - Evaluation runs immediately to verify

5. **Results:**
   ```
   📊 Summary: Processed 3 case(s)
   ✅ Success rate: 2/3 (66.7%)
   💾 Dataset files saved to: evaluation_cases/datasets/
   📋 Metadata saved to: evaluation_cases/metadata/
   ```

### Testing Datasets

```bash
# Test your new dataset entries
python evaluate.py

# View results interactively  
python visualize.py
```

## Code Quality Rules

The system currently evaluates 20+ rules including:

1. **AIK_AI_comment_goal_not_what** - Detects comments that restate code mechanics
2. **AIK_AI_deep_indentation** - Flags deeply nested code (>4 levels)
3. **AIK_AI_long_function** - Detects functions exceeding 50 lines
4. **AIK_AI_no_assignments_in_conditionals** - Finds assignments in if/while conditions
5. **AIK_AI_empty_catch** - Identifies empty catch blocks
6. **AIK_AI_descriptive_names** - Ensures meaningful variable/function names
7. **AIK_AI_single_responsibility** - Checks functions have single purpose
8. **AIK_AI_readable_lines_length** - Flags lines exceeding 120 characters
9. **AIK_AI_no_comments** - Identifies code lacking documentation
10. **AIK_AI_prefer_early_return** - Promotes early returns over deep nesting
11. **AIK_AI_overlapping_index** - Detects overlapping array indices
12. **AIK_AI_giant_file** - Flags files exceeding 300 lines

## Results & Visualization

### Results Storage
```
eval_results/
├── evaluation_1234567890.json
├── evaluation_1234567891.json
└── ...
```

### Interactive Visualization
```bash
python visualize.py
```

## Current Performance

- **Overall accuracy**: 92.9% (134/144 tests) 
- **Multi-rule scoring**: Each rule outcome in multi-rule tests counted separately
- **Perfect rules** (100%): 13 out of 22 rules
- **Good rules** (≥80%): 19 out of 22 rules
- **New rule**: AIK_AI_no_accidental_commits (83.3%) - catches debugging code

## Requirements

- Python 3.7+
- GitHub CLI (`gh`) for PR tools
- Dependencies: `questionary`, `pyyaml`, `python-dotenv`, `anthropic`, `boto3`

## Environment Setup

1. **Install GitHub CLI and authenticate:**
   ```bash
   # Install gh CLI (see https://cli.github.com/)
   gh auth login
   ```

2. **Install Python dependencies:**
   ```bash
   pip install questionary pyyaml python-dotenv anthropic boto3
   ```

3. **Create `.env` file (for judge mode only):**
   ```bash
   # Option 1: Use AWS Bedrock (preferred)
   USE_BEDROCK=true
   BEDROCK_MODEL_ID=claude-4-0-sonnet
   
   # Option 2: Use Anthropic API directly
   ANTHROPIC_API_KEY=your_api_key_here
   ```

## Current Performance

- **Overall accuracy**: 98.2% (108/110 tests)
- **Perfect rules** (100%): 18 out of 21
- **Good rules** (≥80%): 20 out of 21
- **Rules needing improvement**: AIK_AI_safe_regex (80%)

## Development

### Adding Test Cases via PR Feedback
1. Find PRs with relevant code review comments
2. Run: `./pr_feedback.py https://github.com/owner/repo/pull/123`
3. Use interactive UI to select comments and set ground truth
4. Tool automatically creates properly formatted YAML files

### Manual Test Case Creation  
1. Create YAML file in `datasets/RULE_NAME/sample-N.yaml`
2. Follow the format shown above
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
1. Run with judge mode: `python evaluate.py --judge`
2. Use interactive visualizer: `python visualize.py`
3. Check metadata files for context on PR-generated test cases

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

- **pr_feedback.py** is the main tool for building datasets from real-world feedback
- Simple evaluation mode is recommended for CI/CD and regular testing
- Use judge mode when debugging failures or improving rules
- Multi-rule mode tests real PR scenarios against "raw LLM" baseline
- The `should_trigger` flag in YAML files is the ground truth
- Test cases generated from PR feedback include rich metadata for debugging