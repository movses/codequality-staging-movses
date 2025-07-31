from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Optional

from .llm import llm_client
from .prompt_builder import build_cache_parts, build_batch_cache_parts
from .rules import get_enabled_rules
from .code_types import Rule, Finding, AnalysisResult
from .utilities import create_optimal_batches, should_batch_rules, parse_llm_response

MAX_CONCURRENCY = 6


def analyze_file_with_rule(
    file_path: str,
    code: str,
    rule: Rule,
    changed_lines: Optional[set] = None,
    diff: Optional[str] = None,
) -> AnalysisResult:
    """Analyze a file with a single rule."""
    try:
        # Build prompt parts for multi-level caching
        cacheable_parts = build_cache_parts(rule, file_path, code, changed_lines, diff)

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

        print(f"   🤖 Raw LLM Response for {rule.id}:")
        print(f"   📝 Response length: {len(response.content)} chars")
        print(f"   📋 Full response: {response.content}")
        print("   ---")

        findings_data = parse_llm_response(response.content)
        print(f"   ✅ Parsed {len(findings_data)} findings from LLM response")
        
        if findings_data:
            print(f"   📋 Parsed findings data:")
            for i, f_data in enumerate(findings_data, 1):
                print(f"     {i}. Line: {f_data.get('line')}, Rule: {f_data.get('rule')}")
                print(f"        Message: {f_data.get('msg')}")
                if f_data.get('reasoning'):
                    print(f"        💭 Reasoning: {f_data.get('reasoning')}")
                print("        ---")
        
        findings = [
            Finding(line=f["line"], rule=f["rule"], msg=f["msg"], reasoning=f.get("reasoning")) for f in findings_data
        ]

        return AnalysisResult(file_path=file_path, rule_id=rule.id, findings=findings)

    except Exception as error:
        return AnalysisResult(
            file_path=file_path, rule_id=rule.id, findings=[], error=str(error)
        )


def analyze_file_with_batch_rules(
    file_path: str,
    code: str,
    rules: List[Rule],
    changed_lines: Optional[set] = None,
    diff: Optional[str] = None,
) -> List[AnalysisResult]:
    """Analyze a file with multiple rules in a single batch call (cost optimization)."""
    try:
        # Build batch prompt parts for multi-level caching
        cacheable_parts = build_batch_cache_parts(
            rules, file_path, code, changed_lines, diff
        )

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

        rule_ids = [r.id for r in rules]
        print(f"   🤖 Raw Batch LLM Response for rules {rule_ids}:")
        print(f"   📝 Response length: {len(response.content)} chars")
        print(f"   📋 Full response: {response.content}")
        print("   ---")

        findings_data = parse_llm_response(response.content)
        print(f"   ✅ Parsed {len(findings_data)} findings from batch LLM response")

        # Group findings by rule ID
        findings_by_rule = {rule.id: [] for rule in rules}

        for f in findings_data:
            rule_id = f["rule"]
            if rule_id in findings_by_rule:
                findings_by_rule[rule_id].append(
                    Finding(line=f["line"], rule=f["rule"], msg=f["msg"], reasoning=f.get("reasoning"))
                )

        # Create results for each rule
        return [
            AnalysisResult(
                file_path=file_path,
                rule_id=rule.id,
                findings=findings_by_rule[rule.id],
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
    diff: Optional[str] = None,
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
            batches = create_optimal_batches(simple_rules)

            # Process each batch
            for batch in batches:
                batch_results = analyze_file_with_batch_rules(
                    file_path, code, batch, changed_lines, diff
                )
                results.extend(batch_results)
        else:
            # Process individually if batching not beneficial
            for rule in simple_rules:
                result = analyze_file_with_rule(
                    file_path, code, rule, changed_lines, diff
                )
                results.append(result)

    # Process advanced rules individually with concurrency
    if advanced_rules:
        concurrency = max_concurrency or MAX_CONCURRENCY

        if concurrency == 1:
            for rule in advanced_rules:
                result = analyze_file_with_rule(
                    file_path, code, rule, changed_lines, diff
                )
                results.append(result)
        else:
            with ThreadPoolExecutor(max_workers=concurrency) as executor:
                future_to_rule = {
                    executor.submit(
                        analyze_file_with_rule,
                        file_path,
                        code,
                        rule,
                        changed_lines,
                        diff,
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
