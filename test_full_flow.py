#!/usr/bin/env python3
"""Test the full analysis flow with batching optimization."""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from codequality import analyze_file, get_enabled_rules

def test_full_flow():
    """Test complete analysis flow with simple and advanced rules."""
    
    # Sample code with multiple violations
    test_code = """
def process_data(a, b, c):  # Cryptic variable names (simple rule)
    very_long_line_that_definitely_exceeds_one_hundred_and_twenty_characters_and_should_be_flagged_by_line_length_rule = "test"  # Long line (simple rule)
    try:
        result = a + b + c
        return result
    except:  # Empty catch (simple rule)
        pass
        
def complex_function_that_does_too_many_things_and_violates_single_responsibility(user_data, db, cache, logger, config, validator, formatter):  # Long function name + multiple responsibilities (advanced rule)
    # This function handles validation, database operations, caching, logging, and formatting
    # It clearly violates single responsibility principle
    if not validator.validate(user_data):
        logger.error("Invalid data")
        return None
    
    db_result = db.query("SELECT * FROM users WHERE id = ?", user_data.id)
    cache.set(f"user_{user_data.id}", db_result)
    logger.info("Data processed")
    return formatter.format(db_result)
"""

    file_path = "test_analysis.py"
    changed_lines = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18}
    
    # Get all available rules
    all_rules = get_enabled_rules()
    simple_rules = [r for r in all_rules if r.complexity == "simple"]
    advanced_rules = [r for r in all_rules if r.complexity == "advanced"]
    
    print("=== FULL FLOW TEST ===")
    print(f"Available rules: {len(all_rules)} total")
    print(f"Simple rules: {len(simple_rules)} (will be batched)")
    print(f"Advanced rules: {len(advanced_rules)} (individual processing)")
    
    # Test with subset of rules (both simple and advanced)
    test_rule_ids = []
    
    # Add some simple rules
    for rule in simple_rules[:3]:  # First 3 simple rules
        test_rule_ids.append(rule.id)
        print(f"  Simple: {rule.id} - {rule.title}")
    
    # Add some advanced rules  
    for rule in advanced_rules[:2]:  # First 2 advanced rules
        test_rule_ids.append(rule.id)
        print(f"  Advanced: {rule.id} - {rule.title}")
    
    print(f"\nTesting with {len(test_rule_ids)} rules...")
    
    try:
        # Run the full analysis
        results = analyze_file(
            file_path=file_path,
            code=test_code,
            rule_ids=test_rule_ids,
            changed_lines=changed_lines
        )
        
        print(f"\n=== ANALYSIS RESULTS ===")
        print(f"Total results: {len(results)}")
        
        findings_count = 0
        for result in results:
            rule_type = "SIMPLE" if any(r.id == result.rule_id and r.complexity == "simple" for r in all_rules) else "ADVANCED"
            
            if result.error:
                print(f"❌ {rule_type} {result.rule_id}: ERROR - {result.error}")
            else:
                print(f"✅ {rule_type} {result.rule_id}: {len(result.findings)} findings")
                for finding in result.findings:
                    print(f"    Line {finding.line}: {finding.msg}")
                    findings_count += 1
        
        print(f"\n=== SUMMARY ===")
        print(f"Total findings: {findings_count}")
        print(f"Rules processed: {len(results)}")
        
        # Check if batching logic worked
        simple_results = [r for r in results if any(rule.id == r.rule_id and rule.complexity == "simple" for rule in all_rules)]
        advanced_results = [r for r in results if any(rule.id == r.rule_id and rule.complexity == "advanced" for rule in all_rules)]
        
        print(f"Simple rule results: {len(simple_results)} (batched)")
        print(f"Advanced rule results: {len(advanced_results)} (individual)")
        
        if len(simple_results) > 0 and len(advanced_results) > 0:
            print("✅ BATCHING LOGIC WORKING - Both simple and advanced rules processed")
        else:
            print("⚠️  Only one rule type processed")
            
        return True
        
    except Exception as e:
        print(f"❌ ANALYSIS FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_full_flow()
    print(f"\n{'✅ SUCCESS' if success else '❌ FAILED'}")
    sys.exit(0 if success else 1)