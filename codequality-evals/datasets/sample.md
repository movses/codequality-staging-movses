# Test Case Structure

This document describes the structure for test case markdown files.

## Format

Each test case should be a markdown file with the following structure:

```markdown
# Test Case Title

## Description
Brief description of what this test case validates.

## Supported Languages
- javascript
- python
- java
- go
- rust
- typescript

## Old Code
```language
// Original code before changes
```

## New Code  
```language
// Modified code that should trigger the rule
```

## Notes
Additional context or explanation about the test case.
```

## Example

See the actual test case files in the rule directories for concrete examples.

## Filename Convention
- `sample_1.md` - Generic test case
- `sample_1_javascript.md` - Language-specific test case
- `sample_2.md` - Additional generic test case