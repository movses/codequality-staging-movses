import json
from typing import Dict, List, Optional

from .llm import llm_client
from .prompt_builder import build_prompt
from .rules import get_enabled_rules
from .code_types import Rule, Finding, AnalysisResult


def analyze_file_with_rule(file_path: str, code: str, rule: Rule, changed_lines: Optional[set] = None) -> AnalysisResult:
    """Analyze a file with a single rule."""
    try:
        prompt = build_prompt(rule, file_path, code, None, changed_lines)
        response = llm_client.call_llm(prompt)
        
        if not response.content:
            return AnalysisResult(
                file_path=file_path,
                rule_id=rule.id,
                findings=[],
                error='No response from LLM'
            )
        
        try:
            content = response.content.strip()
            
            json_content = content
            if content.startswith('[') and ']' in content:
                bracket_count = 0
                end_pos = 0
                for i, char in enumerate(content):
                    if char == '[':
                        bracket_count += 1
                    elif char == ']':
                        bracket_count -= 1
                        if bracket_count == 0:
                            end_pos = i + 1
                            break
                if end_pos > 0:
                    json_content = content[:end_pos]
            
            findings_data = json.loads(json_content)
            
            if not isinstance(findings_data, list):
                raise ValueError('Response is not an array')
            
            findings = []
            for f in findings_data:
                if (isinstance(f, dict) and 
                    isinstance(f.get('line'), int) and 
                    isinstance(f.get('rule'), str) and 
                    isinstance(f.get('msg'), str)):
                    findings.append(Finding(
                        line=f['line'],
                        rule=f['rule'],
                        msg=f['msg']
                    ))
                    
        except (json.JSONDecodeError, ValueError) as parse_error:
            print(f"Failed to parse LLM response for {rule.id} on {file_path}: {parse_error}")
            return AnalysisResult(
                file_path=file_path,
                rule_id=rule.id,
                findings=[],
                error=f"Failed to parse response: {parse_error}"
            )
        
        return AnalysisResult(
            file_path=file_path,
            rule_id=rule.id,
            findings=findings
        )
        
    except Exception as error:
        print(f"Error analyzing {file_path} with rule {rule.id}: {error}")
        return AnalysisResult(
            file_path=file_path,
            rule_id=rule.id,
            findings=[],
            error=str(error)
        )


def analyze_file(
    file_path: str,
    code: str,
    rules: Optional[List[Rule]] = None,
    changed_lines: Optional[set] = None
) -> List[AnalysisResult]:
    """Analyze a file with multiple rules."""
    rules_to_run = rules or get_enabled_rules()
    
    results = []
    for rule in rules_to_run:
        result = analyze_file_with_rule(file_path, code, rule, changed_lines)
        results.append(result)
    
    return results

