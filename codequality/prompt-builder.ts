import { Rule } from './types';

const PROMPT_TEMPLATE = `You are *Code‑Reviewer*, an automated code‑quality engine.
Rule in focus: {{rule_id}} - {{rule_title}}
Input file path: {{file_path}}
Input code:
"""
{{code}}
"""
TASK:
{{rule_task}}
OUTPUT:
Return **only** a JSON array. Each object must include:
  • \`line\`   → integer, 1‑based line number of the finding (use 1 if whole‑file).
  • \`rule\`   → string, exactly {{rule_id}}.
  • \`msg\`    → short description (< 80 chars).
If no violation, return \`[]\`.`;

export function buildPrompt(rule: Rule, filePath: string, code: string): string {
  return PROMPT_TEMPLATE
    .replace(/{{rule_id}}/g, rule.id)
    .replace(/{{rule_title}}/g, rule.title)
    .replace(/{{file_path}}/g, filePath)
    .replace(/{{code}}/g, code)
    .replace(/{{rule_task}}/g, rule.task);
} 