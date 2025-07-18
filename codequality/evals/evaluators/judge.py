"""LLM-as-a-judge evaluator for code quality analysis."""

from typing import List, Dict, Any
from codequality.llm import llm_client


class LLMJudge:
    """Evaluator that uses LLM to judge if analysis results are correct."""
    
    def __init__(self):
        self.llm = llm_client
    
    def evaluate_test_case(self, old_content: str, new_content: str, 
                          rule_name: str, should_trigger: bool, 
                          actual_findings: List[Dict]) -> Dict[str, Any]:
        """Evaluate a single test case using LLM-as-a-judge.
        
        Args:
            old_content: Original code
            new_content: Modified code  
            rule_name: Name of the rule to evaluate
            should_trigger: Whether this rule should trigger on this change
            actual_findings: Findings returned by the analysis
            
        Returns:
            Dict with verdict and explanation
        """
        # Check if rule actually triggered
        rule_triggered = any(
            finding.get('id', '').endswith(rule_name) or rule_name in finding.get('id', '')
            for finding in actual_findings
        )
        
        # Create evaluation prompt
        prompt = f"""You are evaluating a code quality analysis tool. 

RULE: {rule_name}
EXPECTED: This rule should {"trigger" if should_trigger else "NOT trigger"} on this code change.
ACTUAL: This rule {"triggered" if rule_triggered else "did NOT trigger"}.

OLD CODE:
```
{old_content}
```

NEW CODE:
```
{new_content}
```

ANALYSIS FINDINGS:
{actual_findings}

Question: Is the analysis result correct? Should this rule have triggered on this code change?

Respond with just: CORRECT or INCORRECT
"""
        
        try:
            response = self.llm.call_llm(prompt)
            verdict = response.content.strip().upper()
            
            # Validation
            if verdict not in ['CORRECT', 'INCORRECT']:
                verdict = 'INCORRECT'
                
            return {
                'rule_name': rule_name,
                'expected_trigger': should_trigger,
                'actual_trigger': rule_triggered,
                'verdict': verdict,
                'correct': verdict == 'CORRECT'
            }
            
        except Exception as e:
            return {
                'rule_name': rule_name,
                'expected_trigger': should_trigger,
                'actual_trigger': rule_triggered,
                'verdict': 'ERROR',
                'correct': False,
                'error': str(e)
            }
    
    def calculate_metrics(self, test_results: List[Dict]) -> Dict[str, Any]:
        """Calculate metrics from test results.
        
        Args:
            test_results: List of evaluation results
            
        Returns:
            Metrics dict
        """
        total_tests = len(test_results)
        if total_tests == 0:
            return {
                'total_tests': 0,
                'correct': 0,
                'success_rate': 0.0,
                'rule_performance': {}
            }
        
        correct_count = sum(1 for result in test_results if result.get('correct', False))
        
        # Per-rule performance
        rule_performance = {}
        for result in test_results:
            rule_name = result.get('rule_name', 'unknown')
            if rule_name not in rule_performance:
                rule_performance[rule_name] = {'correct': 0, 'total': 0}
            
            rule_performance[rule_name]['total'] += 1
            if result.get('correct', False):
                rule_performance[rule_name]['correct'] += 1
        
        # Calculate success rates
        for rule_name, stats in rule_performance.items():
            stats['success_rate'] = stats['correct'] / stats['total'] if stats['total'] > 0 else 0.0
        
        return {
            'total_tests': total_tests,
            'correct': correct_count,
            'success_rate': correct_count / total_tests,
            'rule_performance': rule_performance
        }