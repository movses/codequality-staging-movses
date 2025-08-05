# Code Quality Evaluation System

This evaluation system tests the accuracy of AI-powered code quality rules by running them against a comprehensive dataset of test cases.

## Overview

The system evaluates 21 code quality rules across 142+ test cases, using explicit `should_trigger` flags to determine expected behavior. It supports two evaluation modes: a fast simple mode and a detailed LLM judge mode, plus test type filtering for system vs rule tests.

## Quick Start

```bash
# Run simple evaluation (fast, recommended)
python evaluate.py

# Run with LLM judge for detailed analysis
python evaluate.py --judge

# Test specific rule only
python evaluate.py --rule AIK_AI_no_comments

# Test only system behavior (unchanged violations, etc.)
python evaluate.py --test-type system-test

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

## Test Dataset

The evaluation uses YAML test cases organized by rule:

```
datasets/
├── AIK_AI_no_assignments_in_conditionals/
│   ├── sample-1.yaml  # Positive test (should trigger)
│   ├── sample-2.yaml  # Positive test
│   ├── sample-3.yaml  # Positive test
│   ├── sample-4.yaml  # Negative test (should not trigger)
│   └── sample-5.yaml  # Negative test
├── AIK_AI_empty_catch/
│   └── ... (5 test cases)
└── ... (10 more rules)
```

### Test Case Format

Each YAML test case includes:

```yaml
name: deep_indentation_python_pos1
description: Introduces 5-level nesting
should_trigger: true  # Expected behavior
supported_languages:
- javascript
- python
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
language: python
notes: Introduces 5-level nesting exceeding threshold
```

## Code Quality Rules

1. **AIK_AI_no_assignments_in_conditionals** - Detects assignments in if/while conditions
2. **AIK_AI_empty_catch** - Finds empty catch blocks
3. **AIK_AI_ultra_short_var** - Identifies single-letter variables
4. **AIK_AI_deep_indentation** - Flags deeply nested code (>4 levels)
5. **AIK_AI_long_function** - Detects functions exceeding 50 lines
6. **AIK_AI_single_responsibility** - Ensures functions have single purpose
7. **AIK_AI_readable_lines_length** - Checks for lines exceeding 120 characters
8. **AIK_AI_no_comments** - Identifies code lacking documentation
9. **AIK_AI_intentful_names** - Ensures meaningful variable/function names
10. **AIK_AI_fail_fast** - Promotes early returns over deep nesting
11. **AIK_AI_overlapping_index** - Detects overlapping array indices
12. **AIK_AI_giant_file** - Flags files exceeding 300 lines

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

# Filter by test type
python evaluate.py --test-type system-test  # Only system tests
python evaluate.py --test-type rule-test    # Only rule logic tests

# Use different dataset directory
python evaluate.py datasets_v2

# Combine options
python evaluate.py --rule AIK_AI_no_comments --test-type rule-test

# Help
python evaluate.py --help
```

**Test Types:**
- `rule-test`: Tests that validate rule logic (default)
- `system-test`: Tests that validate system behavior (like unchanged violations)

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

- **Overall accuracy**: 94.4% (134/142 tests)
- **Perfect rules** (100%): 13 out of 21 rules
- **Good rules** (≥80%): 18 out of 21 rules  
- **Rules needing improvement**: Excess Anonymous Functions, No Arg Reassignment, Safe Regex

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

### Debugging Failed Tests

1. Run with judge mode for detailed analysis:
   ```bash
   python evaluate.py --judge
   ```

2. Check specific test output in results JSON

3. Use visualize.py to explore failures interactively

## Notes

- Simple mode is recommended for CI/CD and regular testing
- Use judge mode when debugging failures or improving rules
- The `should_trigger` flag in YAML files is the ground truth
- Test balance: ~60% positive tests, ~40% negative tests