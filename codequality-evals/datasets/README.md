# Dataset Structure Documentation

## Overview
The evaluation system uses a standardized dataset format designed for comprehensive code quality testing across multiple programming languages.

## Current Dataset
- **File**: `high_quality_unified.json`
- **Version**: 2.0.0
- **Test Cases**: 30 high-quality, multi-language snippets
- **Languages**: JavaScript, Python, Java, SQL, Go, Rust, TypeScript, C++
- **Expected Accuracy**: 75-85%

## Dataset Schema

### Dataset Structure
```json
{
  "dataset": {
    "name": "dataset_name",
    "version": "2.0.0",
    "description": "Dataset description",
    "difficulty": "mixed|basic|intermediate|advanced",
    "metadata": {
      "total_test_cases": 30,
      "languages": ["javascript", "python", "java", "sql", "go", "rust", "typescript", "cpp"],
      "rules_covered": 12,
      "expected_accuracy": "75-85%",
      "expected_false_positives": "10-15%",
      "notes": "Additional notes about the dataset"
    }
  },
  "test_cases": [...]
}
```

### Test Case Structure
```json
{
  "id": "unique_test_id",
  "name": "Human readable test name",
  "description": "Detailed description of what this test case validates",
  "language": "javascript|python|java|sql|go|rust|typescript|cpp",
  "difficulty": "basic|intermediate|advanced",
  "category": "conditional_logic|exception_handling|naming|etc",
  "old_code": "Original code before changes",
  "new_code": "Modified code that should trigger rules",
  "file_path": "simulated/file/path.ext",
  "expected_findings": [
    {
      "rule_id": "AIK_AI_rule_name",
      "line": 2,
      "message": "Expected finding message",
      "confidence": 0.9
    }
  ],
  "metadata": {
    "tags": ["tag1", "tag2", "tag3"],
    "false_positive_risk": "low|medium|high|very-high|extreme",
    "notes": "Additional notes about this test case"
  }
}
```

## Rules Coverage

The dataset covers all 12 code quality rules:
1. `AIK_AI_no_assignments_in_conditionals` - Assignment in conditional statements
2. `AIK_AI_empty_catch` - Empty exception handlers
3. `AIK_AI_ultra_short_var` - Ultra short variable names
4. `AIK_AI_deep_indentation` - Deep nesting levels
5. `AIK_AI_long_function` - Functions that are too long
6. `AIK_AI_single_responsibility` - Single responsibility principle violations
7. `AIK_AI_readable_lines_length` - Lines that are too long
8. `AIK_AI_no_comments` - Missing comments in complex code
9. `AIK_AI_intentful_names` - Non-descriptive variable names
10. `AIK_AI_fail_fast` - Late validation patterns
11. `AIK_AI_overlapping_index` - Redundant database indexes
12. `AIK_AI_giant_file` - Files that are too large

## Language Distribution

The dataset includes realistic examples from 8 programming languages:
- **JavaScript**: 8 test cases (27%)
- **Python**: 7 test cases (23%)
- **Java**: 5 test cases (17%)
- **SQL**: 3 test cases (10%)
- **Go**: 3 test cases (10%)
- **Rust**: 2 test cases (7%)
- **TypeScript**: 2 test cases (7%)
- **C++**: 1 test case (3%)

## Difficulty Levels

- **Basic**: 8 test cases - Clear violations that should be easy to detect
- **Intermediate**: 12 test cases - Moderate complexity with some context needed
- **Advanced**: 10 test cases - Edge cases and false positive traps

## False Positive Risk Assessment

Test cases are categorized by false positive risk:
- **Low**: 18 test cases - Clear violations
- **Medium**: 3 test cases - Some ambiguity
- **High**: 6 test cases - Legitimate patterns that might be flagged
- **Very-High**: 2 test cases - Idiomatic code that often triggers false positives
- **Extreme**: 1 test case - Highly specialized code patterns

## Usage

Load the dataset using the LocalDatasetLoader:
```python
from codequality.evals.loaders.local_loader import LocalDatasetLoader

loader = LocalDatasetLoader()
dataset = loader.load_dataset('high_quality_unified')
```

The loader supports both the new rich format and legacy formats for backward compatibility.

## Migration from Legacy Format

Old datasets used a simple format:
```json
{
  "old_code": "...",
  "new_code": "...",
  "expected_rules": ["rule_id"]
}
```

The loader automatically converts legacy format to the new rich format with default values.