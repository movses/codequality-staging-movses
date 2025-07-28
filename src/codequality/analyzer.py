import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Optional

from .llm import UnifiedLLMClient, LLMClient, BedrockLLMClient, BEDROCK_AVAILABLE
from .model_config import get_model_for_complexity
from config import USE_BEDROCK
from .prompt_builder import build_prompt
from .rules import get_enabled_rules
from .code_types import Rule, Finding, AnalysisResult

MAX_CONCURRENCY = 6


def _get_llm_client_for_rule(rule: Rule):
    """Get the appropriate LLM client for a rule based on its complexity."""
    model_id = get_model_for_complexity(rule.complexity)
    
    if USE_BEDROCK and BEDROCK_AVAILABLE:
        return BedrockLLMClient(model_id=model_id)
    else:
        return LLMClient(model_id=model_id)


def analyze_file_with_rule(
    file_path: str, code: str, rule: Rule, changed_lines: Optional[set] = None
) -> AnalysisResult:
    """Analyze a file with a single rule."""
    try:
        prompt = build_prompt(rule, file_path, code, None, changed_lines)
        
        # Get appropriate LLM client for this rule's complexity
        llm_client = _get_llm_client_for_rule(rule)
        response = llm_client.call_llm(prompt)

        if not response.content:
            return AnalysisResult(
                file_path=file_path,
                rule_id=rule.id,
                findings=[],
                error="No response from LLM",
            )

        try:
            content = response.content.strip()

            json_content = content
            if content.startswith("[") and "]" in content:
                bracket_count = 0
                end_pos = 0
                for i, char in enumerate(content):
                    if char == "[":
                        bracket_count += 1
                    elif char == "]":
                        bracket_count -= 1
                        if bracket_count == 0:
                            end_pos = i + 1
                            break
                if end_pos > 0:
                    json_content = content[:end_pos]

            findings_data = json.loads(json_content)

            if not isinstance(findings_data, list):
                raise ValueError("Response is not an array")

            findings = []
            for f in findings_data:
                if (
                    isinstance(f, dict)
                    and isinstance(f.get("line"), int)
                    and isinstance(f.get("rule"), str)
                    and isinstance(f.get("msg"), str)
                ):
                    findings.append(
                        Finding(line=f["line"], rule=f["rule"], msg=f["msg"])
                    )

        except (json.JSONDecodeError, ValueError) as parse_error:
            return AnalysisResult(
                file_path=file_path,
                rule_id=rule.id,
                findings=[],
                error=f"Failed to parse response: {parse_error}",
            )

        return AnalysisResult(file_path=file_path, rule_id=rule.id, findings=findings)

    except Exception as error:
        return AnalysisResult(
            file_path=file_path, rule_id=rule.id, findings=[], error=str(error)
        )


def analyze_file(
    file_path: str,
    code: str,
    rule_ids: List[str],
    changed_lines: Optional[set] = None,
    max_concurrency: Optional[int] = None,
) -> List[AnalysisResult]:
    """Analyze a file with multiple rules."""
    rules_to_run = get_enabled_rules()

    rules_to_run = [rule for rule in rules_to_run if rule.id in rule_ids]

    concurrency = max_concurrency or MAX_CONCURRENCY

    # For sequential processing (testing or debugging)
    if concurrency == 1:
        results = []
        for rule in rules_to_run:
            result = analyze_file_with_rule(file_path, code, rule, changed_lines)
            results.append(result)
        return results

    # Concurrent processing with ThreadPoolExecutor
    # The executor handles cases where number of rules isn't divisible by thread count:
    # - 12 rules + 6 threads = 2 rules per thread
    # - 10 rules + 6 threads = 4 threads get 2 rules, 2 threads get 1 rule
    # - 5 rules + 6 threads = 5 threads get 1 rule, 1 thread sits idle
    results = []
    with ThreadPoolExecutor(max_workers=concurrency) as executor:
        future_to_rule = {
            executor.submit(
                analyze_file_with_rule, file_path, code, rule, changed_lines
            ): rule
            for rule in rules_to_run
        }

        # Collect results as they complete
        for future in as_completed(future_to_rule):
            rule = future_to_rule[future]
            try:
                result = future.result()
                results.append(result)
            except Exception as exc:
                # Handle exceptions from individual rule analysis
                error_result = AnalysisResult(
                    file_path=file_path,
                    rule_id=rule.id,
                    findings=[],
                    error=f"Rule analysis failed: {exc}",
                )
                results.append(error_result)

    # Sort results by rule ID for consistent ordering
    results.sort(key=lambda x: x.rule_id)

    return results
