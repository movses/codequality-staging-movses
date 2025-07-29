import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Optional

from .llm import llm_client
from .prompt_builder import build_cache_parts, build_batch_cache_parts, build_system_prompt
from .rules import get_enabled_rules
from .code_types import Rule, Finding, AnalysisResult
from .utilities import (
    create_optimal_batches,
    should_batch_rules,
    analyze_cache_performance,
    performance_tracker
)

MAX_CONCURRENCY = 6


def analyze_file_with_rule(
    file_path: str, code: str, rule: Rule, changed_lines: Optional[set] = None
) -> AnalysisResult:
    """Analyze a file with a single rule."""
    try:
        # Build prompt parts for multi-level caching
        cacheable_parts = build_cache_parts(rule, file_path, code, changed_lines)

        # Use complexity-aware LLM client with multi-level prompt caching
        response = llm_client.call_llm(
            cacheable_parts=cacheable_parts, complexity=rule.complexity
        )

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


def analyze_file_with_batch_rules(
    file_path: str, code: str, rules: List[Rule], changed_lines: Optional[set] = None
) -> List[AnalysisResult]:
    """Analyze a file with multiple rules in a single batch call (cost optimization)."""
    try:
        # Build batch prompt parts for multi-level caching
        cacheable_parts = build_batch_cache_parts(rules, file_path, code, changed_lines)

        # Use Sonnet with caching for batch analysis (always advanced complexity)
        response = llm_client.call_llm(
            cacheable_parts=cacheable_parts, complexity="advanced"
        )

        if not response.content:
            # Return error result for all rules
            return [
                AnalysisResult(
                    file_path=file_path,
                    rule_id=rule.id,
                    findings=[],
                    error="No response from LLM",
                )
                for rule in rules
            ]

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

            # Group findings by rule ID
            findings_by_rule = {}
            for rule in rules:
                findings_by_rule[rule.id] = []

            for f in findings_data:
                if (
                    isinstance(f, dict)
                    and isinstance(f.get("line"), int)
                    and isinstance(f.get("rule"), str)
                    and isinstance(f.get("msg"), str)
                ):
                    rule_id = f["rule"]
                    if rule_id in findings_by_rule:
                        findings_by_rule[rule_id].append(
                            Finding(line=f["line"], rule=f["rule"], msg=f["msg"])
                        )

            # Create results for each rule
            results = []
            for rule in rules:
                results.append(
                    AnalysisResult(
                        file_path=file_path,
                        rule_id=rule.id,
                        findings=findings_by_rule[rule.id],
                    )
                )
            return results

        except (json.JSONDecodeError, ValueError) as parse_error:
            # Return error result for all rules
            return [
                AnalysisResult(
                    file_path=file_path,
                    rule_id=rule.id,
                    findings=[],
                    error=f"Failed to parse response: {parse_error}",
                )
                for rule in rules
            ]

    except Exception as error:
        # Return error result for all rules
        return [
            AnalysisResult(
                file_path=file_path,
                rule_id=rule.id,
                findings=[],
                error=str(error),
            )
            for rule in rules
        ]


def analyze_file(
    file_path: str,
    code: str,
    rule_ids: List[str],
    changed_lines: Optional[set] = None,
    max_concurrency: Optional[int] = None,
) -> List[AnalysisResult]:
    """Analyze a file with multiple rules using intelligent batch optimization."""
    rules_to_run = get_enabled_rules()
    rules_to_run = [rule for rule in rules_to_run if rule.id in rule_ids]

    # Separate simple and advanced rules for optimal processing
    simple_rules = [rule for rule in rules_to_run if rule.complexity == "simple"]
    advanced_rules = [rule for rule in rules_to_run if rule.complexity == "advanced"]

    results = []

    # Process simple rules with intelligent batching
    if simple_rules:
        if should_batch_rules(simple_rules):
            # Create optimal batches based on token limits
            system_prompt = build_system_prompt()
            batches = create_optimal_batches(
                simple_rules, code, system_prompt, file_path=file_path, changed_lines=changed_lines
            )
            
            # Process each batch
            for batch in batches:
                batch_results = analyze_file_with_batch_rules(
                    file_path, code, batch, changed_lines
                )
                results.extend(batch_results)
        else:
            # Process individually if batching not beneficial
            for rule in simple_rules:
                result = analyze_file_with_rule(file_path, code, rule, changed_lines)
                results.append(result)

    # Process advanced rules individually with concurrency
    if advanced_rules:
        concurrency = max_concurrency or MAX_CONCURRENCY

        if concurrency == 1:
            for rule in advanced_rules:
                result = analyze_file_with_rule(file_path, code, rule, changed_lines)
                results.append(result)
        else:
            with ThreadPoolExecutor(max_workers=concurrency) as executor:
                future_to_rule = {
                    executor.submit(
                        analyze_file_with_rule, file_path, code, rule, changed_lines
                    ): rule
                    for rule in advanced_rules
                }

                for future in as_completed(future_to_rule):
                    rule = future_to_rule[future]
                    try:
                        result = future.result()
                        results.append(result)
                    except Exception as exc:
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
