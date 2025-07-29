#!/usr/bin/env python3
"""Cost analysis for Haiku vs Sonnet with caching for simple rules."""

# Estimated pricing (need to verify exact numbers)
PRICING = {
    "claude-3-5-haiku": {
        "input": 0.0005,  # per 1K tokens (estimate)
        "output": 0.002,  # per 1K tokens (estimate)
        "supports_caching": False
    },
    "claude-4-0-sonnet": {
        "input": 0.003,   # per 1K tokens (estimate) 
        "output": 0.015,  # per 1K tokens (estimate)
        "supports_caching": True,
        "cache_discount": 0.9  # 90% discount on cached tokens
    }
}

def analyze_cost_scenarios():
    """Analyze different cost scenarios for simple rules."""
    
    # Assumptions based on test results
    prompt_tokens = 3400  # System + code + rule parts
    output_tokens = 50    # Typical output for findings
    cache_hit_rate = 0.8  # Assume 80% cache hit rate within 5min TTL
    
    print("=== COST ANALYSIS: SIMPLE RULES ===")
    print(f"Assumptions:")
    print(f"- Prompt tokens: {prompt_tokens}")
    print(f"- Output tokens: {output_tokens}")
    print(f"- Cache hit rate: {cache_hit_rate * 100}%")
    print()
    
    # Scenario 1: Current approach - Haiku for simple rules
    haiku_input_cost = (prompt_tokens / 1000) * PRICING["claude-3-5-haiku"]["input"]
    haiku_output_cost = (output_tokens / 1000) * PRICING["claude-3-5-haiku"]["output"]
    haiku_total_cost = haiku_input_cost + haiku_output_cost
    
    print("SCENARIO 1: Haiku (current approach)")
    print(f"- Input cost: ${haiku_input_cost:.6f}")
    print(f"- Output cost: ${haiku_output_cost:.6f}")
    print(f"- Total per call: ${haiku_total_cost:.6f}")
    print()
    
    # Scenario 2: Sonnet with caching
    sonnet_input_base = (prompt_tokens / 1000) * PRICING["claude-4-0-sonnet"]["input"]
    sonnet_input_cached = sonnet_input_base * (1 - PRICING["claude-4-0-sonnet"]["cache_discount"])
    sonnet_output_cost = (output_tokens / 1000) * PRICING["claude-4-0-sonnet"]["output"]
    
    # Average cost considering cache hit rate
    sonnet_avg_input = (sonnet_input_base * (1 - cache_hit_rate)) + (sonnet_input_cached * cache_hit_rate)
    sonnet_total_cost = sonnet_avg_input + sonnet_output_cost
    
    print("SCENARIO 2: Sonnet with caching")
    print(f"- Input cost (no cache): ${sonnet_input_base:.6f}")
    print(f"- Input cost (cached): ${sonnet_input_cached:.6f}")
    print(f"- Average input cost: ${sonnet_avg_input:.6f}")
    print(f"- Output cost: ${sonnet_output_cost:.6f}")
    print(f"- Total per call: ${sonnet_total_cost:.6f}")
    print()
    
    # Comparison
    cost_ratio = sonnet_total_cost / haiku_total_cost
    if sonnet_total_cost < haiku_total_cost:
        savings = ((haiku_total_cost - sonnet_total_cost) / haiku_total_cost) * 100
        print(f"✅ SONNET WITH CACHING IS CHEAPER!")
        print(f"- Cost ratio: {cost_ratio:.2f}x")
        print(f"- Savings: {savings:.1f}%")
    else:
        premium = ((sonnet_total_cost - haiku_total_cost) / haiku_total_cost) * 100
        print(f"❌ Sonnet is more expensive")
        print(f"- Cost ratio: {cost_ratio:.2f}x")
        print(f"- Premium: {premium:.1f}%")
    print()
    
    # Rate limit analysis
    print("=== RATE LIMIT ANALYSIS ===")
    target_rate = 250_000  # tokens per minute
    
    tokens_per_haiku_call = prompt_tokens + output_tokens
    tokens_per_sonnet_call_avg = (prompt_tokens * (1 - cache_hit_rate * PRICING["claude-4-0-sonnet"]["cache_discount"])) + output_tokens
    
    max_haiku_calls = target_rate // tokens_per_haiku_call
    max_sonnet_calls = target_rate // int(tokens_per_sonnet_call_avg)
    
    print(f"With {target_rate:,} tokens/minute budget:")
    print(f"- Haiku: {max_haiku_calls} calls/minute ({tokens_per_haiku_call} tokens/call)")
    print(f"- Sonnet: {max_sonnet_calls} calls/minute (~{int(tokens_per_sonnet_call_avg)} tokens/call avg)")
    print()
    
    # Rule batching analysis
    print("=== RULE BATCHING POTENTIAL ===")
    
    # Estimate simple rule count
    simple_rule_count = 8  # Based on rules directory (12 total - 4 advanced)
    
    # Single batch vs individual calls
    batch_overhead = 200  # Extra tokens for batching multiple rules
    batch_tokens = prompt_tokens + batch_overhead
    individual_total = simple_rule_count * tokens_per_haiku_call
    
    print(f"Simple rules: {simple_rule_count}")
    print(f"Individual Haiku calls: {individual_total} tokens total")
    print(f"Batched Sonnet call: {batch_tokens} tokens")
    
    if batch_tokens < individual_total:
        batch_savings = ((individual_total - batch_tokens) / individual_total) * 100
        print(f"✅ BATCHING SAVES TOKENS!")
        print(f"- Token savings: {batch_savings:.1f}%")
        
        # Cost comparison for batching
        batch_cost_sonnet = (batch_tokens / 1000) * PRICING["claude-4-0-sonnet"]["input"] * (1 - cache_hit_rate * PRICING["claude-4-0-sonnet"]["cache_discount"])
        individual_cost_haiku = simple_rule_count * haiku_total_cost
        
        if batch_cost_sonnet < individual_cost_haiku:
            cost_savings = ((individual_cost_haiku - batch_cost_sonnet) / individual_cost_haiku) * 100
            print(f"✅ BATCHING ALSO SAVES MONEY!")
            print(f"- Cost savings: {cost_savings:.1f}%")
        else:
            print(f"❌ Batching costs more despite token savings")
    else:
        print(f"❌ Batching uses more tokens")

if __name__ == "__main__":
    analyze_cost_scenarios()