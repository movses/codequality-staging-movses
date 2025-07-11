import { Rule } from './types';

export const RULES: Record<string, Rule> = {
  'no-comments': {
    id: 'no-comments',
    title: 'File should contain explanatory comments',
    task: 'If the file contains **zero** comments (`//`, `/* */`, `#`, docstring), emit one finding at line 1 with msg "File has no explanatory comments".',
    enabled: true
  },
  
  'deep-indentation': {
    id: 'deep-indentation',
    title: 'Avoid deep nesting levels',
    task: 'Compute maximum logical nesting depth (count { }, if/for/while/try etc.). If depth > 4, emit one finding at the line where the deepest level starts. Message: "Indentation exceeds 4 levels – consider extraction".',
    enabled: true
  },
  
  'intentful-names': {
    id: 'intentful-names',
    title: 'Use meaningful function and class names',
    task: 'Identify function or class declarations whose identifier length < 3 **or** matches generic verbs (`handle|do|process|get|set`). Emit one finding per offending declaration with line of the identifier. Message: "Name too short or non‑intentful".',
    enabled: true
  },
  
  'giant-file': {
    id: 'giant-file',
    title: 'Avoid overly large files',
    task: 'If total lines > 800 **and** file defines > 5 functions/methods, emit finding at line 1. Skip if ≥95 % lines are constants/JSON‑like literals. Message: "Giant multi‑logic file: split recommended".',
    enabled: true
  },
  
  'long-line': {
    id: 'long-line',
    title: 'Keep lines under 120 characters',
    task: 'For each line whose length > 120 Unicode codepoints, emit a finding on that line. Message: "Line >120 chars – wrap or split".',
    enabled: true
  },
  
  'assign-in-condition': {
    id: 'assign-in-condition',
    title: 'Avoid assignments in conditions',
    task: 'Scan conditions of if/while/for; if an assignment operator (`=` or `:=`) appears that is **not** part of `==`, `===`, `!=`, `<=`, `>=`, flag it. One finding per offending condition at its opening parenthesis line. Message: "Assignment inside condition – possible bug".',
    enabled: true
  },
  
  'ultra-short-var': {
    id: 'ultra-short-var',
    title: 'Use descriptive variable names',
    task: 'Flag variable names ≤2 characters **unless** they are loop counters (i, j, k) or math variables (x, y). One finding per declaration line. Message: "Variable name too short".',
    enabled: true
  },
  
  'empty-catch': {
    id: 'empty-catch',
    title: 'Handle errors in catch blocks',
    task: 'Identify `catch` blocks whose body is empty or only comments. Emit finding at the line containing the `catch` keyword. Message: "Empty catch block – silently swallowing errors".',
    enabled: true
  },
  
  'long-function': {
    id: 'long-function',
    title: 'Keep functions concise',
    task: 'For each function/method: if body lines > 60 **or** number of unique local variables > 10, emit finding at declaration line. Message: "Function too long/complex – extract helpers".',
    enabled: true
  },
  
  'single-responsibility': {
    id: 'single-responsibility',
    title: 'Classes should have single responsibility',
    task: 'Flag classes containing methods that touch ≥3 concern areas: • DB (save/find/query) • HTTP (get/post/handle) • UI/logging/email. Heuristic: look for method names from ≥3 distinct keyword groups. Emit one finding at class declaration line. Message: "Class violates single responsibility".',
    enabled: true
  },
  
  'overlapping-index': {
    id: 'overlapping-index',
    title: 'Avoid redundant database indexes',
    task: 'Given SQL CREATE INDEX statements, if columns of index A are a left‑prefix of index B on same table, flag A. One finding per redundant index line. Message: "Redundant index overlaps composite index".',
    enabled: true
  },
  
  'fail-fast': {
    id: 'fail-fast',
    title: 'Place guard clauses at function start',
    task: 'Within each function, check parameter null/undefined/assert statements. If first such guard appears after the first 10 lines, emit finding at that guard line. Message: "Fail‑fast guard should be at top".',
    enabled: true
  }
};

export function getEnabledRules(): Rule[] {
  return Object.values(RULES).filter(rule => rule.enabled !== false);
}

export function getRuleById(id: string): Rule | undefined {
  return RULES[id];
} 