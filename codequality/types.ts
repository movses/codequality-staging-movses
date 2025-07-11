export interface Rule {
  id: string;
  title: string;
  task: string;
  enabled?: boolean;
}

export interface Finding {
  line: number;
  rule: string;
  msg: string;
}

export interface AnalysisRequest {
  filePath: string;
  code: string;
  rules: Rule[];
}

export interface AnalysisResult {
  filePath: string;
  findings: Finding[];
  ruleId: string;
  error?: string;
}

export interface BatchAnalysisOptions {
  maxConcurrency?: number;
  timeout?: number;
  retryAttempts?: number;
} 