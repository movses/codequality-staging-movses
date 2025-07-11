# Code Quality Analysis System

This module provides LLM-powered code quality analysis using AWS Bedrock and Claude 3.5 Sonnet.

## Features

- **12 Built-in Rules**: From basic style checks to complex architectural patterns
- **Parallel Processing**: Analyze multiple rules concurrently with configurable limits
- **Flexible API**: Analyze single files, multiple files, or specific rules
- **Type-Safe**: Full TypeScript support with comprehensive types

## Setup

1. **Install dependencies:**
   ```bash
   npm install
   npm run build
   ```

2. **Configure Bedrock API Key:**
   For short-term Bedrock API keys, you only need to set the bearer token:
   ```bash
   # Set your Bedrock API key (copy from Bedrock console)
   export AWS_BEARER_TOKEN_BEDROCK=bedrock-api-key-...
   export AWS_REGION=us-east-1  # or your preferred region
   ```

   The AWS SDK will automatically use bearer token authentication - no need for `AWS_ACCESS_KEY_ID` or `AWS_SECRET_ACCESS_KEY`.

3. **Test the setup:**
   ```bash
   npm run dev test.ts
   ```

## Usage

### Basic Analysis

```typescript
import { analyzeFile } from './dist';

const code = `
function add(a, b) {
    return a + b;
}
`;

const results = await analyzeFile('example.js', code);
```

### Analyze with Specific Rules

```typescript
import { analyzeFile, getRuleById } from './dist';

const rules = [
  getRuleById('long-line'),
  getRuleById('empty-catch')
].filter(Boolean);

const results = await analyzeFile('example.js', code, rules);
```

### Batch Analysis with Concurrency Control

```typescript
import { analyzeMultipleFiles } from './dist';

const files = [
  { path: 'src/file1.js', content: '...' },
  { path: 'src/file2.js', content: '...' }
];

const results = await analyzeMultipleFiles(files, undefined, {
  maxConcurrency: 3  // Process 3 rules in parallel per file
});
```

## Available Rules

| Rule ID | Description |
|---------|-------------|
| `no-comments` | Ensures files contain explanatory comments |
| `deep-indentation` | Flags code with nesting depth > 4 levels |
| `intentful-names` | Detects short or generic function/class names |
| `giant-file` | Warns about files > 800 lines with multiple functions |
| `long-line` | Flags lines exceeding 120 characters |
| `assign-in-condition` | Catches assignments inside if/while conditions |
| `ultra-short-var` | Flags variable names ≤ 2 characters |
| `empty-catch` | Detects empty catch blocks |
| `long-function` | Flags functions > 60 lines or > 10 local variables |
| `single-responsibility` | Detects classes mixing multiple concerns |
| `overlapping-index` | Finds redundant SQL indexes |
| `fail-fast` | Ensures guard clauses appear early in functions |

## Configuration

### Concurrency Options

```typescript
interface BatchAnalysisOptions {
  maxConcurrency?: number;  // Default: 3
  timeout?: number;         // Future: per-request timeout
  retryAttempts?: number;   // Future: retry failed requests
}
```

### Sequential vs Parallel Processing

- **Sequential** (`maxConcurrency: 1`): Process one rule at a time
- **Parallel** (default): Process up to 3 rules concurrently
- **Custom**: Set any concurrency limit based on your API limits

## Architecture Decisions

1. **Parallel by Default**: We default to 3 concurrent requests to balance speed and API limits
2. **File-Sequential**: Multiple files are processed sequentially to avoid overwhelming the API
3. **Rule-Parallel**: Rules for a single file can be processed in parallel
4. **Error Resilience**: Individual rule failures don't stop the entire analysis

## Running the Example

```bash
npm run dev example.ts
```

This will demonstrate various usage patterns and show sample output.
