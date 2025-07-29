#!/usr/bin/env python3
"""Test script to verify batch analysis functionality."""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from codequality.analyzer import analyze_file_with_batch_rules
from codequality.code_types import Rule
from codequality.llm import analyze_cache_performance, llm_client

def test_batch_analysis():
    """Test batch analysis with multiple simple rules."""
    
    # Create test simple rules
    simple_rules = [
        Rule(
            id="test_line_length",
            title="Line Length Check",
            task="Flag lines longer than 120 characters",
            complexity="simple"
        ),
        Rule(
            id="test_variable_names",
            title="Variable Name Check", 
            task="Flag variables with cryptic names like single letters",
            complexity="simple"
        ),
        Rule(
            id="test_empty_catch",
            title="Empty Catch Block",
            task="Flag empty catch/except blocks",
            complexity="simple"
        )
    ]
    
    # Test code with multiple violations
    test_code = """
def process_data(a, b):  # Cryptic variable names
    try:
        very_long_line_that_definitely_exceeds_one_hundred_and_twenty_characters_and_should_be_flagged_by_our_line_length_rule = "test"
        result = a + b
        return result
    except:  # Empty catch block
        pass
"""

    file_path = "test_batch.py"
    changed_lines = {1, 2, 3, 4, 5, 6, 7, 8}
    
    print("=== BATCH ANALYSIS TEST ===")
    print(f"Testing {len(simple_rules)} simple rules in batch...")
    
    # Test batch analysis
    results = analyze_file_with_batch_rules(file_path, test_code, simple_rules, changed_lines)
    
    print(f"\nResults:")
    for result in results:
        print(f"Rule {result.rule_id}:")
        if result.error:
            print(f"  Error: {result.error}")
        else:
            print(f"  Findings: {len(result.findings)}")
            for finding in result.findings:
                print(f"    Line {finding.line}: {finding.msg}")
    
    # Test individual vs batch comparison
    print("\n=== COST COMPARISON ===")
    
    # Get the last LLM response for cache analysis
    # Note: This is a simplified test - in production we'd track metrics differently
    try:
        from codequality.prompt_builder import build_batch_cache_parts
        cacheable_parts = build_batch_cache_parts(simple_rules, file_path, test_code, changed_lines)
        
        # Make another call to test caching
        print("Testing cache hit...")
        response = llm_client.call_llm(cacheable_parts=cacheable_parts, complexity="advanced")
        cache_perf = analyze_cache_performance(response)
        
        print(f"Cache performance: {cache_perf}")
        
        if cache_perf['cache_hit']:
            print("✅ Batch caching working!")
            efficiency = cache_perf['cache_efficiency'] * 100
            print(f"Cache efficiency: {efficiency:.1f}%")
        else:
            print("❌ No cache hit detected")
            
        # Calculate token savings
        total_chars = sum(len(part) for part in cacheable_parts)
        batch_tokens = total_chars // 4
        individual_tokens = batch_tokens * len(simple_rules)  # Rough estimate if done individually
        
        token_savings = ((individual_tokens - batch_tokens) / individual_tokens) * 100
        print(f"\nToken efficiency:")
        print(f"- Batch approach: ~{batch_tokens} tokens")
        print(f"- Individual approach: ~{individual_tokens} tokens")
        print(f"- Savings: {token_savings:.1f}%")
        
    except Exception as e:
        print(f"Error in cache testing: {e}")

if __name__ == "__main__":
    test_batch_analysis()