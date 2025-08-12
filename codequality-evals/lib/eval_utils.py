"""Evaluation utilities for rule processing, statistics, and display."""

import unicodedata
from typing import Dict, Any, List, Tuple
from pathlib import Path
from datetime import datetime


# Configuration constants
LANGUAGE_EXTENSIONS = {
    'js': 'javascript', 'jsx': 'javascript', 'ts': 'typescript', 'tsx': 'typescript',
    'py': 'python', 'java': 'java', 'cs': 'csharp', 'go': 'go',
    'rb': 'ruby', 'php': 'php', 'vue': 'vue'
}

STATUS_EMOJIS = {
    'pass': '✅',
    'fail': '❌', 
    'warning': '⚠️',
    'info': '💡',
    'excellent': '🟢',
    'good': '🟡',
    'poor': '🔴',
    'no_tests': '⚪'
}

ACCURACY_MOODS = {
    'excellent': "٩(◕‿◕)۶",  # >= 0.95
    'good': "(｡◕‿◕｡)",        # >= 0.85  
    'okay': "(｡･ω･｡)",        # >= 0.75
    'poor': "(╯︵╰)"          # < 0.75
}


# Rule name formatting
def format_rule_name(rule_id: str) -> str:
    """Format rule ID to readable name."""
    return rule_id.replace("AIK_AI_", "").replace("_", " ").title()


def get_rule_display_id(rule_id: str) -> str:
    """Get the rule ID for display (keeping full ID but handling renames)."""
    # Handle legacy rule renames
    if rule_id == 'AIK_AI_fail_fast':
        return 'AIK_AI_prefer_early_return'
    return rule_id


def determine_language_from_extension(file_path: str) -> str:
    """Determine language from file extension."""
    ext = Path(file_path).suffix.lstrip('.')
    return LANGUAGE_EXTENSIONS.get(ext, 'generic')


# Status and emoji utilities
def get_status_emoji_by_accuracy(accuracy: float) -> str:
    """Get status emoji based on accuracy threshold."""
    if accuracy >= 0.8:
        return STATUS_EMOJIS['excellent']
    elif accuracy >= 0.6:
        return STATUS_EMOJIS['good']
    else:
        return STATUS_EMOJIS['poor']


def get_accuracy_mood(accuracy: float) -> str:
    """Get kaomoji mood based on accuracy."""
    if accuracy >= 0.95:
        return ACCURACY_MOODS['excellent']
    elif accuracy >= 0.85:
        return ACCURACY_MOODS['good']
    elif accuracy >= 0.75:
        return ACCURACY_MOODS['okay']
    else:
        return ACCURACY_MOODS['poor']


# Accuracy calculations
def calculate_accuracy(passed: int, total: int) -> float:
    """Calculate accuracy percentage."""
    return passed / total if total > 0 else 0.0


def calculate_rule_accuracy_from_results(results: List[Dict[Any, Any]]) -> Dict[str, Dict[str, Any]]:
    """Calculate per-rule accuracy statistics from detailed results."""
    rule_accuracy = {}
    
    for result in results:
        rule_id = get_rule_display_id(result['rule_id'])
        
        if rule_id not in rule_accuracy:
            rule_accuracy[rule_id] = {
                'total_tests': 0,
                'passed': 0,
                'failed': 0,
                'accuracy': 0,
                'test_details': []
            }
        
        rule_accuracy[rule_id]['total_tests'] += 1
        
        if result['correct']:
            rule_accuracy[rule_id]['passed'] += 1
        else:
            rule_accuracy[rule_id]['failed'] += 1
        
        # Add test details
        rule_accuracy[rule_id]['test_details'].append({
            'test_name': result['test_name'],
            'file_name': result.get('file_name', ''),
            'status': 'PASS' if result['correct'] else 'FAIL',
            'expected_rules': result.get('expected_rules', []),
            'triggered_rules': result.get('triggered_rules', []),
            'true_positives': result.get('true_positives', []),
            'false_positives': result.get('false_positives', []),
            'false_negatives': result.get('false_negatives', [])
        })
        
        # Recalculate accuracy
        total = rule_accuracy[rule_id]['total_tests']
        passed = rule_accuracy[rule_id]['passed']
        rule_accuracy[rule_id]['accuracy'] = calculate_accuracy(passed, total)
    
    return rule_accuracy


def get_overall_statistics(results: List[Dict[Any, Any]]) -> Dict[str, Any]:
    """Calculate overall evaluation statistics."""
    if not results:
        return {
            'total_tests': 0,
            'passed_tests': 0,
            'failed_tests': 0,
            'overall_accuracy': 0.0
        }
    
    total_tests = len(results)
    passed_tests = sum(1 for r in results if r.get('correct', False))
    failed_tests = total_tests - passed_tests
    overall_accuracy = calculate_accuracy(passed_tests, total_tests)
    
    return {
        'total_tests': total_tests,
        'passed_tests': passed_tests,
        'failed_tests': failed_tests,
        'overall_accuracy': overall_accuracy
    }


# Data extraction utilities
def extract_data_from_evaluation_result(data: Dict[Any, Any]) -> Tuple[Dict[str, Any], Dict[str, Dict[str, Any]]]:
    """Extract summary and rule accuracy from evaluation result (handles both old and new formats)."""
    if 'metadata' in data:
        # New format
        summary = {
            'overall_accuracy': data['summary']['overall_accuracy'],
            'total_tests': data['summary']['total_tests'],
            'passed_tests': data['summary']['passed_tests'],
            'failed_tests': data['summary']['failed_tests'],
            'execution_time_seconds': data['metadata']['execution_time_seconds'],
            'evaluation_date': data['metadata']['evaluation_date'],
            'dataset_directory': data['metadata']['dataset_directory']
        }
        
        rule_accuracy = data['rule_accuracy']
        
        # Handle legacy rule renames in rule_accuracy
        if 'AIK_AI_fail_fast' in rule_accuracy and 'AIK_AI_prefer_early_return' not in rule_accuracy:
            rule_accuracy['AIK_AI_prefer_early_return'] = rule_accuracy.pop('AIK_AI_fail_fast')
    
    else:
        # Old format - build from results
        results = data.get('results', [])
        overall_stats = get_overall_statistics(results)
        
        summary = {
            'overall_accuracy': data['summary'].get('success_rate', 0),
            'total_tests': data['summary']['total_tests'],
            'passed_tests': data['summary']['passed'],
            'failed_tests': data['summary']['failed'],
            'execution_time_seconds': data['summary'].get('elapsed_time', 0),
            'evaluation_date': None,  # Not available in old format
            'dataset_directory': 'datasets'  # Default
        }
        
        # If timestamp available, format it
        timestamp = data.get('timestamp', data.get('evaluation_timestamp'))
        if timestamp:
            summary['evaluation_date'] = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
        
        rule_accuracy = calculate_rule_accuracy_from_results(results)
    
    return summary, rule_accuracy


def collect_failed_tests(rule_accuracy: Dict[str, Dict[str, Any]], 
                        detailed_results: List[Dict[Any, Any]] = None) -> List[Tuple[str, Dict[str, Any]]]:
    """Collect all failed tests from rule accuracy data."""
    failed_tests = []
    
    # Get failures from rule accuracy
    for rule_id, rule_data in rule_accuracy.items():
        display_rule_id = get_rule_display_id(rule_id)
        for test in rule_data.get('test_details', []):
            if test['status'] == 'FAIL':
                failed_tests.append((display_rule_id, test))
    
    # Also check detailed_results for any additional failures
    if detailed_results:
        for result in detailed_results:
            if not result.get('correct', True):
                rule_id = result.get('rule_id', '')
                display_rule_id = get_rule_display_id(rule_id)
                
                # Check if already added (by test_name AND file_name)
                test_name = result.get('test_name', '')
                file_name = result.get('file_name', '')
                already_added = any(
                    test[1].get('test_name') == test_name and 
                    test[1].get('file_name') == file_name 
                    for test in failed_tests
                )
                
                if not already_added:
                    failed_tests.append((display_rule_id, result))
    
    return failed_tests


def sort_rules_by_performance(rule_accuracy: Dict[str, Dict[str, Any]], 
                             reverse: bool = False) -> List[Tuple[str, Dict[str, Any]]]:
    """Sort rules by accuracy performance."""
    rules_with_tests = [
        (rule_id, rule_data) 
        for rule_id, rule_data in rule_accuracy.items() 
        if rule_data['total_tests'] > 0
    ]
    
    return sorted(rules_with_tests, key=lambda x: x[1]['accuracy'], reverse=reverse)


def create_bar_chart(value: int, max_value: int, width: int = 20) -> str:
    """Create a simple ASCII bar chart."""
    if max_value == 0:
        return "░" * width
    
    filled = int((value / max_value) * width)
    return "█" * filled + "░" * (width - filled)


# Token metrics display with cyberpunk aesthetic
def format_line(content: str, width: int = 58) -> str:
    """Format a line to exactly fit the table width, accounting for unicode characters."""
    # Remove existing ║ characters and strip
    clean_content = content.replace('║', '').strip()
    
    # Calculate display width accounting for unicode
    display_width = 0
    for char in clean_content:
        if unicodedata.east_asian_width(char) in ('F', 'W'):  # Full/Wide width
            display_width += 2
        else:
            display_width += 1
    
    # Pad to exact width
    target_width = width - 2  # -2 for the borders
    padding_needed = target_width - display_width
    
    if padding_needed > 0:
        clean_content = clean_content + " " * padding_needed
    elif padding_needed < 0:
        # Truncate if too long
        clean_content = clean_content[:target_width]
        
    return f"║ {clean_content} ║"


def print_token_metrics(data: Dict[Any, Any]) -> None:
    """Print token usage metrics with cyberpunk aesthetic and kaomojis."""
    # Check if token data exists in the metadata
    if 'metadata' not in data or 'token_stats' not in data.get('metadata', {}):
        return
    
    stats = data['metadata']['token_stats']
    
    # Fixed-width table approach
    width = 58
    
    # Cyberpunk/retro ASCII art display with kaomoji
    print("\n╔" + "═"*width + "╗")
    header = "◄ TOKEN METRICS ►  (◕‿◕)".center(width - 2)
    print(f"║ {header} ║")
    print("╠" + "═"*width + "╣")
    
    # Format data lines
    calls_line = f"▸ CALLS     │ {stats['total_calls']:>6,} │ Runtime: {stats['elapsed_seconds']:>6.1f}s"
    print(format_line(calls_line, width))
    
    print("╟" + "─"*width + "╢")
    
    input_line = f"▸ INPUT     │ {stats['total_input_tokens']:>7,} │ Avg/call: {stats['avg_input_per_call']:>5.0f}"
    print(format_line(input_line, width))
    
    output_line = f"▸ OUTPUT    │ {stats['total_output_tokens']:>7,} │ Avg/call: {stats['avg_output_per_call']:>5.0f}"
    print(format_line(output_line, width))
    
    print("╟" + "─"*width + "╢")
    
    total_line = f"▸ TOTAL     │ {stats['total_tokens']:>7,} │ Rate: {stats['tokens_per_minute']:>8.0f}/min"
    print(format_line(total_line, width))
    
    # Cache info
    if stats.get('cache_read_tokens', 0) > 0 or stats.get('cache_write_tokens', 0) > 0:
        print("╟" + "─"*width + "╢")
        if stats.get('cache_read_tokens', 0) > 0:
            # Calculate actual savings: cache hits save ~90% of cost
            total_tokens_without_cache = stats['total_input_tokens'] + stats['cache_read_tokens']
            cache_hit_percentage = (stats['cache_read_tokens'] / total_tokens_without_cache) if total_tokens_without_cache > 0 else 0
            savings_percent = cache_hit_percentage * 90  # Cache hits save ~90%
            cache_emoji = "٩(◕‿◕)۶" if savings_percent > 50 else "(｡･ω･｡)"
            cache_hit_line = f"▸ CACHE HIT │ {stats['cache_read_tokens']:>7,} │ {savings_percent:>5.1f}% saved  {cache_emoji}"
            print(format_line(cache_hit_line, width))
        if stats.get('cache_write_tokens', 0) > 0:
            cache_new_line = f"▸ CACHE NEW │ {stats['cache_write_tokens']:>7,} │ Written ✧･ﾟ"
            print(format_line(cache_new_line, width))
    
    # Efficiency with kaomoji
    if stats['tokens_per_minute'] > 10000:
        efficiency = "(ﾉ◕ヮ◕)ﾉ*:･ﾟ✧"  # Super fast!
    elif stats['tokens_per_minute'] > 5000:
        efficiency = "(｡◕‿◕｡)"  # Good speed
    else:
        efficiency = "(¬_¬)"  # Could be faster
    
    print("╟" + "─"*width + "╢")
    efficiency_line = f"Efficiency: {efficiency}"
    print(format_line(efficiency_line, width))
    print("╚" + "═"*width + "╝")


def print_header(title: str, width: int = 80) -> None:
    """Print a formatted header."""
    print("=" * width)
    print(f"{title:^{width}}")
    print("=" * width)