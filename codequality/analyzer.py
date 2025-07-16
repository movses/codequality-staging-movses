import json
from typing import Dict, List, Optional

from .llm import llm_client
from .prompt_builder import build_prompt
from .rules import get_enabled_rules
from .code_types import Rule, Finding, AnalysisResult


def analyze_file_with_rule(file_path: str, code: str, rule: Rule, changed_lines: Optional[set] = None) -> AnalysisResult:
    """Analyze a file with a single rule.
    
    Args:
        file_path: Path to the file being analyzed
        code: The code content to analyze
        rule: The rule to apply
        changed_lines: Optional set of changed line numbers for PR analysis
        
    Returns:
        AnalysisResult with findings and any errors
    """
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
            # Extract JSON from response (Claude sometimes adds explanatory text after JSON)
            content = response.content.strip()
            
            # Try to find JSON array boundaries
            json_content = content
            if content.startswith('[') and ']' in content:
                # Find the first complete JSON array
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
            
            # Validate the response structure
            if not isinstance(findings_data, list):
                raise ValueError('Response is not an array')
            
            # Validate and convert each finding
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
    """Analyze a file with multiple rules.
    
    Args:
        file_path: Path to the file being analyzed
        code: The code content to analyze
        rules: Optional list of rules to apply (uses all enabled rules if None)
        options: Optional batch analysis options
        changed_lines: Optional set of changed line numbers for PR analysis
        
    Returns:
        List of AnalysisResult objects
    """
    rules_to_run = rules or get_enabled_rules()
    
    # Sequential processing (default for MVP)
    results = []
    for rule in rules_to_run:
        result = analyze_file_with_rule(file_path, code, rule, changed_lines)
        results.append(result)
    
    return results

