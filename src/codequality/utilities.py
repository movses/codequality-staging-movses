"""Utility functions for code quality analysis optimization."""

from typing import List, Optional, Dict, Any
import time
from functools import lru_cache

from .code_types import Rule, LLMResponse


# =============================================================================
# TOKEN COUNTING UTILITIES
# =============================================================================

def estimate_tokens_for_claude(text: str) -> int:
    """
    Estimate Claude token count using character-based approximation.
    
    Claude's tokenizer produces ~20-30% more tokens than OpenAI's tokenizer.
    Character-to-token ratio is approximately 3.8 characters per token.
    
    Args:
        text: Input text to estimate tokens for
        
    Returns:
        Estimated token count
    """
    if not text:
        return 0
    return max(1, len(text) // 4)  # Conservative estimate


def estimate_batch_tokens(
    rules: List[Rule], 
    code: str, 
    system_prompt: str,
    file_path: str = "",
    changed_lines: Optional[set] = None
) -> int:
    """
    Estimate total tokens for a complete rule batch analysis.
    
    Args:
        rules: List of rules to include in batch
        code: Source code to analyze
        system_prompt: System prompt text
        file_path: Path to the file being analyzed
        changed_lines: Set of changed line numbers
        
    Returns:
        Estimated total token count for the batch
    """
    # System prompt tokens
    system_tokens = estimate_tokens_for_claude(system_prompt)
    
    # Code context tokens (includes file path and line numbers)
    code_with_lines = "\n".join(f"{i+1}: {line}" for i, line in enumerate(code.split("\n")))
    code_context = f"Input file path: {file_path}\n\nCODE (with line numbers):\n\"\"\"\n{code_with_lines}\n\"\"\"\n"
    
    if changed_lines:
        changed_lines_str = ", ".join(str(line) for line in sorted(changed_lines))
    else:
        changed_lines_str = "ALL LINES"
    code_context += f"\nCHANGED LINES: {changed_lines_str}"
    
    code_tokens = estimate_tokens_for_claude(code_context)
    
    # Rule batch tokens
    rule_descriptions = []
    for rule in rules:
        rule_descriptions.append(f"- {rule.id}: {rule.title}\n  Task: {rule.task}")
    
    rule_batch_text = f"BATCH ANALYSIS: Analyze the code above for violations of ALL the following rules in the changed lines only.\n\nRULES TO CHECK:\n"
    rule_batch_text += "\n\n".join(rule_descriptions)
    rule_batch_text += "\n\nFor each violation found, return a separate finding object with the appropriate rule ID.\nReturn findings for ALL applicable rules in a single JSON array."
    
    rule_tokens = estimate_tokens_for_claude(rule_batch_text)
    
    return system_tokens + code_tokens + rule_tokens


@lru_cache(maxsize=128)
def get_cached_token_estimate(text_hash: str, text_length: int) -> int:
    """
    Cached token estimation for frequently used text patterns.
    
    Args:
        text_hash: Hash of the text content
        text_length: Length of the text in characters
        
    Returns:
        Estimated token count
    """
    return estimate_tokens_for_claude("x" * text_length)


# =============================================================================
# BATCH OPTIMIZATION UTILITIES  
# =============================================================================

def should_batch_rules(rules: List[Rule]) -> bool:
    """
    Determine if batching is beneficial for the given rule set.
    
    Args:
        rules: List of rules to potentially batch
        
    Returns:
        True if batching is recommended, False otherwise
    """
    if not rules:
        return False
    
    # Only batch simple rules
    simple_rules = [r for r in rules if r.complexity == "simple"]
    if len(simple_rules) != len(rules):
        return False  # Mixed complexity, don't batch
    
    # Batch only if we have 3+ rules (overhead not worth it for 1-2 rules)
    return len(rules) >= 3


def create_optimal_batches(
    rules: List[Rule], 
    code: str,
    system_prompt: str,
    max_batch_tokens: int = 3500,
    file_path: str = "",
    changed_lines: Optional[set] = None
) -> List[List[Rule]]:
    """
    Split rules into optimal batches based on token limits.
    
    Args:
        rules: List of rules to batch
        code: Source code being analyzed
        system_prompt: System prompt text
        max_batch_tokens: Maximum tokens per batch
        file_path: Path to file being analyzed
        changed_lines: Set of changed line numbers
        
    Returns:
        List of rule batches, each within token limits
    """
    if not rules:
        return []
    
    if not should_batch_rules(rules):
        # Return individual rules if batching not beneficial
        return [[rule] for rule in rules]
    
    # Sort rules by complexity for consistent batching
    sorted_rules = sorted(rules, key=lambda r: (r.complexity, r.id))
    
    batches = []
    current_batch = []
    
    # Estimate base tokens (system + code, shared across all batches)
    base_tokens = (
        estimate_tokens_for_claude(system_prompt) +
        estimate_tokens_for_claude(code) +
        100  # Overhead for formatting, file path, etc.
    )
    
    current_batch_tokens = base_tokens
    
    for rule in sorted_rules:
        # Estimate tokens for adding this rule
        rule_tokens = estimate_tokens_for_claude(f"{rule.id}: {rule.title}\nTask: {rule.task}")
        
        # Check if adding this rule would exceed the limit
        if current_batch and (current_batch_tokens + rule_tokens > max_batch_tokens):
            # Start a new batch
            batches.append(current_batch)
            current_batch = [rule]
            current_batch_tokens = base_tokens + rule_tokens
        else:
            # Add to current batch
            current_batch.append(rule)
            current_batch_tokens += rule_tokens
    
    # Add the final batch if it has rules
    if current_batch:
        batches.append(current_batch)
    
    return batches


def calculate_batch_efficiency(
    individual_cost: float,
    batch_cost: float, 
    rule_count: int
) -> Dict[str, float]:
    """
    Calculate efficiency metrics for batch vs individual processing.
    
    Args:
        individual_cost: Total cost of processing rules individually
        batch_cost: Cost of processing rules in batch
        rule_count: Number of rules in the comparison
        
    Returns:
        Dictionary with efficiency metrics
    """
    if individual_cost == 0:
        return {"savings_percentage": 0.0, "cost_ratio": 1.0, "per_rule_savings": 0.0}
    
    savings = individual_cost - batch_cost
    savings_percentage = (savings / individual_cost) * 100
    cost_ratio = batch_cost / individual_cost
    per_rule_savings = savings / rule_count if rule_count > 0 else 0
    
    return {
        "savings_percentage": savings_percentage,
        "cost_ratio": cost_ratio,
        "per_rule_savings": per_rule_savings,
        "absolute_savings": savings
    }


# =============================================================================
# CACHE ANALYSIS UTILITIES
# =============================================================================

def analyze_cache_performance(response: LLMResponse) -> Dict[str, Any]:
    """
    Analyze cache performance from LLM response.
    
    Args:
        response: LLM response containing usage information
        
    Returns:
        Dictionary with cache performance metrics
    """
    if not response.usage:
        return {"cache_hit": False, "cache_efficiency": 0.0}

    cache_read = response.usage.get("cacheReadInputTokens", 0)
    cache_write = response.usage.get("cacheWriteInputTokens", 0)
    total_input = response.usage.get("inputTokens", 0)

    cache_hit = cache_read > 0
    cache_efficiency = cache_read / total_input if total_input > 0 else 0.0

    return {
        "cache_hit": cache_hit,
        "cache_read_tokens": cache_read,
        "cache_write_tokens": cache_write,
        "total_input_tokens": total_input,
        "cache_efficiency": cache_efficiency,  # Percentage of tokens served from cache
    }


def calculate_cache_savings(
    total_tokens: int,
    cached_tokens: int,
    cache_discount: float = 0.9
) -> Dict[str, float]:
    """
    Calculate cost savings from prompt caching.
    
    Args:
        total_tokens: Total input tokens
        cached_tokens: Tokens served from cache
        cache_discount: Discount rate for cached tokens (default 90%)
        
    Returns:
        Dictionary with cache savings metrics
    """
    if total_tokens == 0:
        return {"savings_percentage": 0.0, "cost_ratio": 1.0}
    
    # Cost without caching
    full_cost = total_tokens
    
    # Cost with caching (cached tokens get discount)
    uncached_tokens = total_tokens - cached_tokens
    cached_cost = cached_tokens * (1 - cache_discount)
    total_cost_with_cache = uncached_tokens + cached_cost
    
    savings = full_cost - total_cost_with_cache
    savings_percentage = (savings / full_cost) * 100 if full_cost > 0 else 0
    cost_ratio = total_cost_with_cache / full_cost if full_cost > 0 else 1.0
    
    return {
        "savings_percentage": savings_percentage,
        "cost_ratio": cost_ratio,
        "absolute_savings": savings,
        "cached_token_percentage": (cached_tokens / total_tokens) * 100 if total_tokens > 0 else 0
    }


# =============================================================================
# PERFORMANCE MONITORING UTILITIES
# =============================================================================

class PerformanceTracker:
    """Track and analyze batching performance metrics."""
    
    def __init__(self):
        self.batch_metrics = []
        self.cache_metrics = []
    
    def log_batch_performance(
        self,
        batch_size: int,
        tokens_used: int,
        processing_time: float,
        cache_hit: bool,
        cost_estimate: float = 0.0
    ):
        """
        Log batch processing performance.
        
        Args:
            batch_size: Number of rules in the batch
            tokens_used: Total tokens consumed
            processing_time: Time taken for processing
            cache_hit: Whether cache was utilized
            cost_estimate: Estimated cost of the operation
        """
        metric = {
            "timestamp": time.time(),
            "batch_size": batch_size,
            "tokens_used": tokens_used,
            "processing_time": processing_time,
            "cache_hit": cache_hit,
            "cost_estimate": cost_estimate,
            "tokens_per_second": tokens_used / processing_time if processing_time > 0 else 0
        }
        self.batch_metrics.append(metric)
    
    def get_performance_summary(self, last_n: Optional[int] = None) -> Dict[str, Any]:
        """
        Get summary of recent performance metrics.
        
        Args:
            last_n: Number of recent metrics to include (None for all)
            
        Returns:
            Dictionary with performance summary
        """
        metrics = self.batch_metrics[-last_n:] if last_n else self.batch_metrics
        
        if not metrics:
            return {"total_batches": 0}
        
        total_batches = len(metrics)
        avg_batch_size = sum(m["batch_size"] for m in metrics) / total_batches
        avg_tokens = sum(m["tokens_used"] for m in metrics) / total_batches
        avg_time = sum(m["processing_time"] for m in metrics) / total_batches
        cache_hit_rate = sum(1 for m in metrics if m["cache_hit"]) / total_batches * 100
        total_cost = sum(m["cost_estimate"] for m in metrics)
        
        return {
            "total_batches": total_batches,
            "avg_batch_size": avg_batch_size,
            "avg_tokens_per_batch": avg_tokens,
            "avg_processing_time": avg_time,
            "cache_hit_percentage": cache_hit_rate,
            "total_estimated_cost": total_cost,
            "tokens_per_second": avg_tokens / avg_time if avg_time > 0 else 0
        }


# Global performance tracker instance
performance_tracker = PerformanceTracker()


# =============================================================================
# CONFIGURATION UTILITIES
# =============================================================================

def get_optimization_config() -> Dict[str, Any]:
    """
    Get current optimization configuration.
    
    Returns:
        Dictionary with optimization settings
    """
    return {
        "max_batch_tokens": 3500,
        "min_rules_for_batching": 3,
        "cache_discount_rate": 0.9,
        "estimation_chars_per_token": 4.0,
        "enable_performance_tracking": True,
        "batch_timeout_seconds": 30.0
    }


def validate_batch_configuration(
    rules: List[Rule],
    estimated_tokens: int,
    config: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    Validate batch configuration against limits and best practices.
    
    Args:
        rules: Rules to be batched
        estimated_tokens: Estimated token count for the batch
        config: Configuration overrides
        
    Returns:
        Validation results with recommendations
    """
    if config is None:
        config = get_optimization_config()
    
    issues = []
    recommendations = []
    
    # Check batch size
    if len(rules) < config["min_rules_for_batching"]:
        issues.append(f"Batch size ({len(rules)}) below minimum ({config['min_rules_for_batching']})")
        recommendations.append("Consider individual processing for small rule sets")
    
    # Check token limits
    if estimated_tokens > config["max_batch_tokens"]:
        issues.append(f"Estimated tokens ({estimated_tokens}) exceed limit ({config['max_batch_tokens']})")
        recommendations.append("Split into smaller batches or increase token limit")
    
    # Check rule complexity consistency
    complexities = set(rule.complexity for rule in rules)
    if len(complexities) > 1:
        issues.append(f"Mixed rule complexities: {complexities}")
        recommendations.append("Batch only rules of same complexity")
    
    return {
        "valid": len(issues) == 0,
        "issues": issues,
        "recommendations": recommendations,
        "estimated_tokens": estimated_tokens,
        "batch_size": len(rules)
    }