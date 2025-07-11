import { llmClient } from './llm';
import { buildPrompt } from './prompt-builder';
import { Rule, Finding, AnalysisResult, BatchAnalysisOptions } from './types';
import { getEnabledRules } from './rules';

export async function analyzeFileWithRule(
  filePath: string,
  code: string,
  rule: Rule
): Promise<AnalysisResult> {
  try {
    const prompt = buildPrompt(rule, filePath, code);
    const response = await llmClient.callLLM(prompt);
    
    if (!response.content) {
      return {
        filePath,
        ruleId: rule.id,
        findings: [],
        error: 'No response from LLM'
      };
    }

    // Parse the JSON response
    let findings: Finding[];
    try {
      findings = JSON.parse(response.content);
      // Validate the response structure
      if (!Array.isArray(findings)) {
        throw new Error('Response is not an array');
      }
      // Validate each finding
      findings = findings.filter(f => 
        typeof f.line === 'number' && 
        typeof f.rule === 'string' && 
        typeof f.msg === 'string'
      );
    } catch (parseError) {
      console.error(`Failed to parse LLM response for ${rule.id} on ${filePath}:`, parseError);
      return {
        filePath,
        ruleId: rule.id,
        findings: [],
        error: `Failed to parse response: ${parseError}`
      };
    }

    return {
      filePath,
      ruleId: rule.id,
      findings
    };
  } catch (error) {
    console.error(`Error analyzing ${filePath} with rule ${rule.id}:`, error);
    return {
      filePath,
      ruleId: rule.id,
      findings: [],
      error: String(error)
    };
  }
}

export async function analyzeFile(
  filePath: string,
  code: string,
  rules?: Rule[],
  options?: BatchAnalysisOptions
): Promise<AnalysisResult[]> {
  const rulesToRun = rules || getEnabledRules();
  const maxConcurrency = options?.maxConcurrency || 3; // Default to 3 parallel requests
  
  if (maxConcurrency === 1) {
    // Sequential processing
    const results: AnalysisResult[] = [];
    for (const rule of rulesToRun) {
      const result = await analyzeFileWithRule(filePath, code, rule);
      results.push(result);
    }
    return results;
  } else {
    // Parallel processing with concurrency limit
    const results: AnalysisResult[] = [];
    const queue = [...rulesToRun];
    const inProgress = new Set<Promise<AnalysisResult>>();
    
    while (queue.length > 0 || inProgress.size > 0) {
      // Start new tasks up to the concurrency limit
      while (queue.length > 0 && inProgress.size < maxConcurrency) {
        const rule = queue.shift()!;
        const promise = analyzeFileWithRule(filePath, code, rule);
        inProgress.add(promise);
        
        promise.then(result => {
          results.push(result);
          inProgress.delete(promise);
        }).catch(error => {
          console.error('Unexpected error in parallel processing:', error);
          inProgress.delete(promise);
        });
      }
      
      // Wait for at least one task to complete
      if (inProgress.size > 0) {
        await Promise.race(inProgress);
      }
    }
    
    return results;
  }
}

export async function analyzeMultipleFiles(
  files: Array<{ path: string; content: string }>,
  rules?: Rule[],
  options?: BatchAnalysisOptions
): Promise<Map<string, AnalysisResult[]>> {
  const results = new Map<string, AnalysisResult[]>();
  
  // Process files sequentially to avoid overwhelming the API
  for (const file of files) {
    const fileResults = await analyzeFile(file.path, file.content, rules, options);
    results.set(file.path, fileResults);
  }
  
  return results;
} 