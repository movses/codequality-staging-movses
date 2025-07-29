__version__ = "1.0.0"

from .analyzer import analyze_file, analyze_file_with_rule, analyze_file_with_batch_rules, MAX_CONCURRENCY
from .pr_analysis import (
    analyze_pr,
    run,
    get_changed_lines,
    format_finding,
    group_files_into_pairs,
    extract_relative_path,
)
from .llm import llm_client, LLMClient
from .rules import RULES, get_enabled_rules, get_rule_by_id
from .prompt_builder import build_cache_parts, build_batch_cache_parts
from .utilities import (
    analyze_cache_performance,
    estimate_tokens_for_claude,
    estimate_batch_tokens,
    should_batch_rules,
    create_optimal_batches,
    calculate_batch_efficiency,
    performance_tracker
)
from .code_types import (
    Rule,
    Finding,
    AnalysisRequest,
    AnalysisResult,
    LLMCallOptions,
    LLMResponse,
)

__all__ = [
    "analyze_file",
    "analyze_file_with_rule", 
    "analyze_file_with_batch_rules",
    "analyze_pr",
    "run",
    "get_changed_lines",
    "format_finding",
    "group_files_into_pairs",
    "extract_relative_path",
    "llm_client",
    "LLMClient",
    "RULES",
    "get_enabled_rules",
    "get_rule_by_id",
    "build_cache_parts",
    "build_batch_cache_parts",
    # Utilities
    "analyze_cache_performance",
    "estimate_tokens_for_claude",
    "estimate_batch_tokens",
    "should_batch_rules",
    "create_optimal_batches",
    "calculate_batch_efficiency",
    "performance_tracker",
    # Types
    "Rule",
    "Finding",
    "AnalysisRequest",
    "AnalysisResult",
    "LLMCallOptions",
    "LLMResponse",
    "MAX_CONCURRENCY",
]
