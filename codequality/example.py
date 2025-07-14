"""
Example usage of the code quality analysis system.
"""

from . import analyze_file, analyze_multiple_files, get_rule_by_id, get_enabled_rules
from .types import BatchAnalysisOptions


def run_example():
    """Run example usage of the code quality analysis system."""
    
    # Example 1: Analyze a single file with all enabled rules
    print('=== Example 1: Analyzing a single file ===')
    sample_code = """
function add(a, b) {
    return a + b;
}

function x(data) {
    if (val = getData()) {
        try {
            processData(val);
        } catch(e) {
            // ignore
        }
    }
}
"""

    results = analyze_file('example.js', sample_code)
    
    for result in results:
        print(f"\nRule: {result.rule_id}")
        if result.error:
            print(f"  Error: {result.error}")
        elif len(result.findings) == 0:
            print('  No issues found')
        else:
            for finding in result.findings:
                print(f"  Line {finding.line}: {finding.msg}")

    # Example 2: Analyze with specific rules only
    print('\n\n=== Example 2: Analyzing with specific rules ===')
    specific_rules = [
        get_rule_by_id('intentful-names'),
        get_rule_by_id('empty-catch'),
        get_rule_by_id('assign-in-condition')
    ]
    specific_rules = [rule for rule in specific_rules if rule is not None]

    specific_results = analyze_file('example.js', sample_code, specific_rules)
    total_findings = sum(len(r.findings) for r in specific_results)
    print(f"Found {total_findings} issues with specific rules")

    # Example 3: Analyze multiple files with concurrency control
    print('\n\n=== Example 3: Analyzing multiple files ===')
    files = [
        {
            'path': 'src/utils.js',
            'content': """// Utility functions
function processUserData(u) { return u; }"""
        },
        {
            'path': 'src/long-file.js',
            'content': '\n'.join(['const x = 1;'] * 150)
        }
    ]

    multi_results = analyze_multiple_files(
        files, 
        None, 
        BatchAnalysisOptions(max_concurrency=2)
    )
    
    for file_path, file_results in multi_results.items():
        print(f"\nFile: {file_path}")
        total_findings = sum(len(r.findings) for r in file_results)
        print(f"  Total findings: {total_findings}")


def main():
    """Run the example."""
    run_example()


if __name__ == '__main__':
    main() 