#!/usr/bin/env python3
"""Test with explicit cache monitoring."""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from codequality import analyze_file, get_enabled_rules
from codequality.llm import llm_client
import time

def test_with_cache_monitoring():
    """Test analysis with explicit cache monitoring."""
    
    test_code = """
def process_data(a, b):  # Short variable names
    very_long_line_that_definitely_exceeds_one_hundred_and_twenty_characters_and_should_be_flagged_by_line_length_rule = "test"
    try:
        return a + b
    except:  # Empty catch
        pass
"""

    # Get simple rules only for cleaner test
    all_rules = get_enabled_rules()
    simple_rules = [r for r in all_rules if r.complexity == "simple"][:3]
    rule_ids = [r.id for r in simple_rules]
    
    print("=== CACHE MONITORING TEST ===")
    print(f"Testing with {len(rule_ids)} simple rules (will be batched)")
    
    # First run
    print("\n--- FIRST RUN (cache write) ---")
    start_time = time.time()
    results1 = analyze_file("test.py", test_code, rule_ids, {1,2,3,4,5,6})
    first_time = time.time() - start_time
    print(f"First run took: {first_time:.2f}s")
    print(f"Results: {len(results1)} rules processed")
    
    # Small delay to ensure we're within cache TTL
    print("Waiting 1 second...")
    time.sleep(1)
    
    # Second run
    print("\n--- SECOND RUN (should hit cache) ---")
    start_time = time.time()
    results2 = analyze_file("test.py", test_code, rule_ids, {1,2,3,4,5,6})
    second_time = time.time() - start_time
    print(f"Second run took: {second_time:.2f}s")
    print(f"Results: {len(results2)} rules processed")
    
    # Compare results
    print(f"\n--- PERFORMANCE COMPARISON ---")
    print(f"First run:  {first_time:.2f}s")
    print(f"Second run: {second_time:.2f}s")
    
    if second_time < first_time * 0.8:  # Expect at least 20% speedup from caching
        print("✅ LIKELY CACHE HIT - Second run significantly faster")
    elif second_time < first_time:
        print("🟡 POSSIBLE CACHE HIT - Second run slightly faster")
    else:
        print("❌ NO CACHE BENEFIT - Second run same speed or slower")
    
    # Check if results are consistent
    findings1 = sum(len(r.findings) for r in results1)
    findings2 = sum(len(r.findings) for r in results2)
    
    if findings1 == findings2:
        print(f"✅ CONSISTENT RESULTS - Both runs found {findings1} findings")
    else:
        print(f"❌ INCONSISTENT RESULTS - First: {findings1}, Second: {findings2}")
    
    return results1, results2

if __name__ == "__main__":
    test_with_cache_monitoring()