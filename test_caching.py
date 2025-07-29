#!/usr/bin/env python3
"""Test script to verify AWS Bedrock prompt caching with expanded system prompt."""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from codequality.prompt_builder import build_cache_parts
from codequality.llm import UnifiedLLMClient, analyze_cache_performance
from codequality.code_types import Rule

def test_caching():
    """Test caching with expanded system prompt."""
    
    # Create a test rule (advanced to use Sonnet with caching)
    test_rule = Rule(
        id="test_rule",
        title="Test Rule for Caching",
        task="Test if caching works with expanded prompt",
        complexity="advanced"
    )
    
    # Large test code to ensure we exceed token limits
    test_code = """
def process_user_data(user_input, database_connection, cache_manager, logger, config):
    '''Process user data with multiple responsibilities - this function is too long and complex'''
    try:
        # Validate input - this could be a separate function
        if not user_input or len(user_input.strip()) == 0:
            logger.error("Empty user input provided")
            return None
            
        # Parse input data - another potential function
        data_parts = user_input.split(',')
        if len(data_parts) < 3:
            logger.error("Insufficient data parts in user input")
            return None
            
        # Database operations - could be abstracted
        query = "SELECT * FROM users WHERE id = %s AND status = %s AND created_date > %s"
        cursor = database_connection.cursor()
        cursor.execute(query, (data_parts[0], data_parts[1], data_parts[2]))
        results = cursor.fetchall()
        
        # Cache operations - separate responsibility
        cache_key = f"user_{data_parts[0]}_{data_parts[1]}"
        if cache_manager.exists(cache_key):
            cached_data = cache_manager.get(cache_key)
            logger.info(f"Found cached data for key: {cache_key}")
        else:
            cache_manager.set(cache_key, results, expire=config.cache_ttl)
            logger.info(f"Cached new data for key: {cache_key}")
            
        # Data transformation - yet another responsibility 
        transformed_results = []
        for row in results:
            transformed_row = {
                'id': row[0],
                'name': row[1], 
                'email': row[2],
                'status': row[3],
                'created': row[4].strftime('%Y-%m-%d') if row[4] else None
            }
            transformed_results.append(transformed_row)
            
        # Business logic processing - separate concern
        filtered_results = []
        for item in transformed_results:
            if item['status'] == 'active':
                # Apply business rules
                if config.include_recent_only:
                    from datetime import datetime, timedelta
                    cutoff_date = datetime.now() - timedelta(days=config.recent_days)
                    if datetime.strptime(item['created'], '%Y-%m-%d') >= cutoff_date:
                        filtered_results.append(item)
                else:
                    filtered_results.append(item)
                    
        # Output formatting - another responsibility
        if config.output_format == 'json':
            import json
            return json.dumps(filtered_results, indent=2)
        elif config.output_format == 'csv':
            import csv
            from io import StringIO
            output = StringIO()
            if filtered_results:
                writer = csv.DictWriter(output, fieldnames=filtered_results[0].keys())
                writer.writeheader()
                writer.writerows(filtered_results)
            return output.getvalue()
        else:
            return str(filtered_results)
            
    except Exception as e:
        logger.error(f"Error processing user data: {str(e)}")
        return None
""" * 3  # Triple the code to ensure we have enough content

    file_path = "test_file.py"
    changed_lines = {1, 2, 3, 10, 15, 20, 25, 30}
    
    # Build cache parts
    cache_parts = build_cache_parts(test_rule, file_path, test_code, changed_lines)
    
    print("=== CACHE PARTS TOKEN ANALYSIS ===")
    for i, part in enumerate(cache_parts):
        chars = len(part)
        estimated_tokens = chars // 4
        print(f"Part {i+1}: {chars} chars (~{estimated_tokens} tokens)")
    
    total_chars = sum(len(part) for part in cache_parts)
    total_tokens = total_chars // 4
    print(f"Total: {total_chars} chars (~{total_tokens} tokens)")
    
    if total_tokens < 1024:
        print(f"⚠️  WARNING: Total estimated tokens ({total_tokens}) below 1024 minimum for caching")
    else:
        print(f"✅ Total estimated tokens ({total_tokens}) exceeds 1024 minimum for caching")
    
    # Test with unified client
    print("\n=== TESTING CACHING ===")
    client = UnifiedLLMClient()
    
    try:
        # First call - should write to cache
        print("First call (cache write)...")
        response1 = client.call_llm(cache_parts, complexity="advanced")
        cache_perf1 = analyze_cache_performance(response1)
        print(f"Cache performance: {cache_perf1}")
        
        # Second call - should read from cache
        print("Second call (cache read)...")
        response2 = client.call_llm(cache_parts, complexity="advanced")
        cache_perf2 = analyze_cache_performance(response2)
        print(f"Cache performance: {cache_perf2}")
        
        if cache_perf2['cache_hit']:
            print("✅ CACHING SUCCESSFUL!")
        else:
            print("❌ NO CACHE HIT DETECTED")
            
    except Exception as e:
        print(f"Error during testing: {e}")

if __name__ == "__main__":
    test_caching()