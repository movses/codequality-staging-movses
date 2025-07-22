# CLAUDE.md - Code Quality Module

This file provides guidance for working with the Code Quality module in `src/codequality/`.

## Module Overview

The Code Quality module is an AI-powered code analysis system that uses LLMs (Large Language Models) to detect code quality issues. It's designed to integrate with the main SAST pipeline and can analyze both full files and PR diffs.

## Core Architecture

### Key Components

- **`analyzer.py`**: Core analysis engine with concurrent processing using ThreadPoolExecutor
- **`llm.py`**: LLM client abstraction supporting both Anthropic API and AWS Bedrock
- **`rules.py`**: Rule management system that loads YAML-based code quality rules
- **`prompt_builder.py`**: Constructs prompts for LLM analysis with precise instructions
- **`code_types.py`**: Type definitions for rules, findings, and analysis results
- **`pr_analysis.py`**: Specialized analysis for pull request diffs

### LLM Integration

The module supports two LLM backends:
- **Anthropic Direct API**: Default using `claude-sonnet-4-20250514`
- **AWS Bedrock**: Multiple Claude models with region-specific configurations

Model configurations in `llm.py`:
- `claude-3-5-sonnet` (eu-central-1)
- `claude-3-5-sonnet-v2` (us-east-1) 
- `claude-3-7-sonnet` (us-east-1)
- `claude-4-0-sonnet` (us-east-1)
- `claude-3-5-haiku` (us-east-1)

### Rule System

Rules are defined in YAML files in `/rules_codequality/` directory:

```yaml
rules:
  - id: rule_identifier
    pattern: Brief description
    message: Detailed analysis task
```

Current rules include:
- `assign_in_condition.yaml`: Assignment in conditional statements
- `deep_indentation.yaml`: Excessive nesting levels
- `empty_catch.yaml`: Empty catch blocks
- `fail_fast.yaml`: Early return patterns
- `giant_file.yaml`: Large file detection
- `intentful_names.yaml`: Variable naming conventions
- `long_function.yaml`: Function length analysis
- `long_line.yaml`: Line length violations
- `no_comments.yaml`: Missing documentation
- `overlapping_index.yaml`: Loop index issues
- `single_responsibility.yaml`: Single responsibility principle
- `ultra_short_var.yaml`: Variable name length

## Key Functions

### Core Analysis
```python
from codequality.analyzer import analyze_file

# Analyze a file with all enabled rules
results = analyze_file(file_path, code_content)

# Analyze with specific rules and changed lines (for PR analysis)
results = analyze_file(file_path, code_content, rules=custom_rules, changed_lines={1, 5, 10})
```

### PR Analysis
```python
from codequality.pr_analysis import analyze_pr

# Analyze changes between old and new file content
findings = analyze_pr(file_path, old_content, new_content)
```

### Rule Management
```python
from codequality.rules import get_enabled_rules, get_rule_by_id

# Get all enabled rules
rules = get_enabled_rules()

# Get specific rule
rule = get_rule_by_id("long_function")
```

## Concurrency

The analyzer uses `ThreadPoolExecutor` with `MAX_CONCURRENCY = 6` for parallel rule execution. This can be controlled via the `max_concurrency` parameter in `analyze_file()`.

## Integration Points

### Main Handler Integration
Called from `src/handler.py` in the `run_ai_scanner()` function:
```python
sarif_results = codequality.run("/var/lib/rules_codequality", working_dir)
```

### SARIF Output
The module generates SARIF-compliant output for integration with the main SAST pipeline. Findings include:
- Rule ID and message
- Line numbers and code snippets  
- File locations with source mappings
- Fingerprints for deduplication

## Configuration

Environment variables (from `config.py`):
- `USE_BEDROCK`: Enable AWS Bedrock instead of Anthropic API
- `BEDROCK_MODEL_ID`: Specific Bedrock model to use

## Error Handling

The module includes comprehensive error handling:
- LLM API failures return empty results with error messages
- Invalid JSON responses are caught and logged
- File processing errors are isolated per rule
- Large files (>50KB) are skipped to prevent timeouts

## Development Notes

- Rules are cached at module level for performance
- JSON parsing handles malformed LLM responses gracefully
- The prompt template enforces strict JSON-only output
- Changed line filtering ensures PR analysis only flags new issues
- File pairs are automatically grouped for commit comparison

## Docker Setup & Credentials

### Issue: LLM Client Fallback Logic
The current implementation has a flaw in credential fallback:

**Problem**: The LLM client choice is made at import time based on `USE_BEDROCK` and `BEDROCK_AVAILABLE` flags, not dynamically when AWS calls fail. This means:

```python
# In llm.py - client chosen at module load time
if USE_BEDROCK and BEDROCK_AVAILABLE:  # Default: True + True
    llm_client = BedrockLLMClient()     # Always chosen, even without AWS creds
else:
    llm_client = LLMClient()            # Never reached when boto3 installed
```

**Impact**: Even with `ANTHROPIC_API_KEY` set, the module tries Bedrock and fails with "Unable to locate credentials".

### Docker Credential Solutions

#### Method 1: Environment Variables
Add to `.env.sample` or docker-compose environment:
```bash
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
AWS_REGION=us-east-1
```

#### Method 2: Mount AWS Directory
```yaml
# docker-compose.yml
services:
  sast:
    volumes:
      - ~/.aws:/root/.aws:ro
```

#### Method 3: Force Anthropic (Immediate Workaround)
```bash
USE_BEDROCK=false
ANTHROPIC_API_KEY=your_key
```

### Future Testing Plans

#### Pytest Structure
Plan to add comprehensive test coverage:

**Unit Tests** (`test_unit/`):
- `test_analyzer.py` - Core analysis logic
- `test_llm_client.py` - LLM API interactions with mocking
- `test_rules.py` - Rule loading and validation
- `test_prompt_builder.py` - Prompt generation logic

**Integration Tests** (`test_integration/`):
- `test_full_analysis.py` - End-to-end file analysis
- `test_pr_analysis.py` - PR diff analysis workflows
- `test_credential_fallback.py` - AWS/Anthropic credential scenarios

**Test Utilities** (`test_fixtures/`):
- Sample code files for testing
- Mock rule configurations
- Expected SARIF output formats

**Commands**:
```bash
python3 -m pytest src/codequality/tests/           # Run all codequality tests
python3 -m pytest src/codequality/tests/unit/      # Unit tests only
python3 -m pytest src/codequality/tests/integration/ --slow  # Integration tests
```