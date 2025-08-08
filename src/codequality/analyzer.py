from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Optional, Tuple

from config import CODE_QUALITY_THREADS
from logger import logger as LOG

from .llm import llm_client
from .prompt_builder import build_cache_parts, build_batch_cache_parts, build_explanation_cache_parts
from .rules import get_enabled_rules
from .code_types import Rule, Finding, AnalysisResult
from .utilities import create_optimal_batches, should_batch_rules, parse_llm_response
import os


def generate_violation_explanation(
    code: str, 
    rule: Rule,
    line_number: int,
    basic_issue: str
) -> str:
    """Generate a detailed explanation for a detected violation using full context."""
    try:
        # Build cached prompt parts for multi-level caching
        cacheable_parts = build_explanation_cache_parts(
            rule, line_number, basic_issue, code
        )
        
        # Make LLM call for explanation with multi-level caching
        response = llm_client.call_llm(cacheable_parts=cacheable_parts)
        
        if response.content:
            return response.content.strip()
        else:
            return basic_issue  # Fallback to basic issue if no explanation
            
    except Exception as e:
        LOG.debug(f"Failed to generate explanation: {e}")
        return basic_issue  # Fallback to basic issue on error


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

        # Use LLM client with multi-level prompt caching
        response = llm_client.call_llm(cacheable_parts=cacheable_parts)

        if not response.content:
            return AnalysisResult(
                file_path=file_path,
                rule_id=rule.id,
                priority=rule.priority,
                findings=[],
                error="No response from LLM",
            )

        LOG.debug(f"Response: {response.content}")

        # Parse raw LLM response to get ALL analysis data including violation field
        import json

        violation_detected = None
        try:
            raw_analysis = json.loads(response.content.strip())
            if isinstance(raw_analysis, list) and len(raw_analysis) > 0:
                analysis_item = raw_analysis[0]
                violation_detected = analysis_item.get("violation", False)
                LOG.debug(
                    f"RAW ANALYSIS - Violation: {violation_detected}, Reasoning: {analysis_item.get('reasoning', 'No reasoning')}"
                )
        except (json.JSONDecodeError, KeyError, IndexError, TypeError):
            LOG.debug("Could not parse raw analysis")

        findings_data = parse_llm_response(response.content, rule.confidence_threshold)

        findings = []
        for f in findings_data:
            # Generate detailed explanation using full context
            detailed_msg = generate_violation_explanation(
                code, rule, f["line"], f["msg"]
            )
            
            findings.append(Finding(
                line=f["line"],
                rule=f["rule"],
                msg=detailed_msg,  # Use the detailed explanation
                reasoning=f.get("reasoning"),
                confidence=f.get("confidence"),
            ))

        return AnalysisResult(
            file_path=file_path,
            rule_id=rule.id,
            priority=rule.priority,
            findings=findings,
            llm_detected_violation=violation_detected,
        )

    except Exception as error:
        return AnalysisResult(
            file_path=file_path, rule_id=rule.id, priority=rule.priority, findings=[], error=str(error)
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

        # Use Sonnet with caching for batch analysis
        response = llm_client.call_llm(cacheable_parts=cacheable_parts)

        if not response.content:
            # Return error result for all rules
            return [
                AnalysisResult(
                    file_path=file_path,
                    rule_id=rule.id,
                    priority=rule.priority,
                    findings=[],
                    error="No response from LLM",
                )
                for rule in rules
            ]

        rule_ids = [r.id for r in rules]
        LOG.debug(f"Batch LLM Response for {rule_ids}: {response.content}")

        # Use the lowest confidence threshold among all rules in the batch
        min_confidence_threshold = min(rule.confidence_threshold for rule in rules)
        findings_data = parse_llm_response(response.content, min_confidence_threshold)

        if findings_data:
            for finding in findings_data:
                if finding.get("reasoning"):
                    LOG.debug(f"Reasoning: {finding.get('reasoning')}")

        # Group findings by rule ID and apply individual rule confidence thresholds
        findings_by_rule = {rule.id: [] for rule in rules}
        rule_thresholds = {rule.id: rule.confidence_threshold for rule in rules}

        for f in findings_data:
            rule_id = f["rule"]
            if rule_id in findings_by_rule:
                # Apply individual rule confidence threshold
                confidence = f.get("confidence")
                if confidence is None or confidence >= rule_thresholds[rule_id]:
                    # Find the rule object for explanation generation
                    rule_obj = next((r for r in rules if r.id == rule_id), None)
                    if rule_obj:
                        # Generate detailed explanation using full context
                        detailed_msg = generate_violation_explanation(
                            code, rule_obj, f["line"], f["msg"]
                        )
                    else:
                        detailed_msg = f["msg"]  # Fallback
                    
                    findings_by_rule[rule_id].append(
                        Finding(
                            line=f["line"],
                            rule=f["rule"],
                            msg=detailed_msg,  # Use detailed explanation
                            reasoning=f.get("reasoning"),
                            confidence=f.get("confidence"),
                        )
                    )

        # Create results for each rule
        return [
            AnalysisResult(
                file_path=file_path,
                rule_id=rule.id,
                priority=rule.priority,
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
                priority=rule.priority,
                findings=[],
                error=str(error),
            )
            for rule in rules
        ]


def _filter_rules_by_complexity(rules: List[Rule]) -> Tuple[List[Rule], List[Rule]]:
    """Separate rules by complexity level."""
    simple_rules = [rule for rule in rules if rule.complexity == "simple"]
    advanced_rules = [rule for rule in rules if rule.complexity == "advanced"]
    return simple_rules, advanced_rules


def _process_simple_rules(
    simple_rules: List[Rule],
    file_path: str,
    code: str,
    changed_lines: Optional[set],
    diff: Optional[str],
) -> List[AnalysisResult]:
    """Process simple rules with intelligent batching."""
    results = []

    if should_batch_rules(simple_rules):
        batches = create_optimal_batches(simple_rules)
        for batch in batches:
            batch_results = analyze_file_with_batch_rules(
                file_path, code, batch, changed_lines, diff
            )
            results.extend(batch_results)
    else:
        # Process individually if batching not beneficial
        for rule in simple_rules:
            result = analyze_file_with_rule(file_path, code, rule, changed_lines, diff)
            results.append(result)

    return results


def _process_advanced_rules_sequential(
    advanced_rules: List[Rule],
    file_path: str,
    code: str,
    changed_lines: Optional[set],
    diff: Optional[str],
) -> List[AnalysisResult]:
    """Process advanced rules sequentially."""
    results = []
    for rule in advanced_rules:
        result = analyze_file_with_rule(file_path, code, rule, changed_lines, diff)
        results.append(result)
    return results


def _process_advanced_rules_concurrent(
    advanced_rules: List[Rule],
    file_path: str,
    code: str,
    changed_lines: Optional[set],
    diff: Optional[str],
    max_concurrency: int,
) -> List[AnalysisResult]:
    """Process advanced rules with concurrency."""
    results = []

    with ThreadPoolExecutor(max_workers=max_concurrency) as executor:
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
                    priority=rule.priority,
                    findings=[],
                    error=f"Rule analysis failed: {exc}",
                )
                results.append(error_result)

    return results


def analyze_file(
    file_path: str,
    code: str,
    rule_ids: List[str],
    changed_lines: Optional[set] = None,
    diff: Optional[str] = None,
    max_concurrency: Optional[int] = None,
) -> List[AnalysisResult]:
    """Analyze a file with multiple rules using intelligent batch optimization."""
    # Filter and prepare rules
    rules_to_run = get_enabled_rules()
    if rule_ids:  # Only filter if rule_ids is not empty
        rules_to_run = [rule for rule in rules_to_run if rule.id in rule_ids]

    simple_rules, advanced_rules = _filter_rules_by_complexity(rules_to_run)

    results = []

    # Process simple rules with batching
    if simple_rules:
        simple_results = _process_simple_rules(
            simple_rules, file_path, code, changed_lines, diff
        )
        results.extend(simple_results)

    # Process advanced rules with optional concurrency
    if advanced_rules:
        concurrency = max_concurrency or CODE_QUALITY_THREADS

        if concurrency == 1:
            advanced_results = _process_advanced_rules_sequential(
                advanced_rules, file_path, code, changed_lines, diff
            )
        else:
            advanced_results = _process_advanced_rules_concurrent(
                advanced_rules, file_path, code, changed_lines, diff, concurrency
            )

        results.extend(advanced_results)

    # Sort results by rule ID for consistent ordering
    results.sort(key=lambda x: x.rule_id)
    return results
