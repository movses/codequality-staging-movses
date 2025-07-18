"""Evaluation runner for AI-powered code quality analysis."""

import time
from typing import List
from dataclasses import dataclass

from .loaders.local_loader import LocalDatasetLoader
from .evaluators.judge import LLMJudge
from .collectors.results_collector import ResultsCollector
from codequality.pr_analysis import analyze_pr
from .config import config


@dataclass
class EvaluationSummary:
    """Summary of evaluation results."""
    dataset_name: str
    total_tests: int
    correct: int
    success_rate: float
    rule_performance: dict
    execution_time: float
    results: List[dict]


class EvalRunner:
    """Main evaluation runner that orchestrates the entire evaluation process."""
    
    def __init__(self):
        self.loader = LocalDatasetLoader()
        self.evaluator = LLMJudge()
        self.collector = None  # Will be initialized with output_dir in run_evaluation
    
    def run_evaluation(self, dataset_name: str = None, 
                      output_dir: str = None) -> EvaluationSummary:
        """Run evaluation on a dataset."""
        dataset_name = dataset_name or config.runner.default_dataset_name
        output_dir = output_dir or config.runner.default_output_dir
        
        print(f"🚀 Starting evaluation for dataset: {dataset_name}")
        
        # Initialize collector with output directory
        self.collector = ResultsCollector(output_dir)
        
        # Load dataset
        print("📂 Loading dataset...")
        dataset = self.loader.load_dataset(dataset_name)
        print(f"✅ Loaded {len(dataset.test_cases)} test cases")
        
        start_time = time.time()
        all_results = []
        
        # Process each test case
        for i, test_case in enumerate(dataset.test_cases):
            print(f"🔍 Running test {i+1}/{len(dataset.test_cases)}")
            
            try:
                # Run AI analysis
                findings = analyze_pr(
                    file_path=f"test_snippet_{i}.js",
                    old_content=test_case.old_code,
                    new_content=test_case.new_code
                )
                
                print(f"  📊 Found {len(findings)} findings")
                
                # Get all available rules from the findings
                all_available_rules = [
                    "AIK_AI_no_assignments_in_conditionals",
                    "AIK_AI_empty_catch", 
                    "AIK_AI_ultra_short_var",
                    "AIK_AI_deep_indentation",
                    "AIK_AI_long_function",
                    "AIK_AI_single_responsibility", 
                    "AIK_AI_readable_lines_length",
                    "AIK_AI_no_comments",
                    "AIK_AI_intentful_names",
                    "AIK_AI_fail_fast",
                    "AIK_AI_overlapping_index",
                    "AIK_AI_giant_file"
                ]
                
                # Evaluate each rule for this test case
                for rule_id in all_available_rules:
                    should_trigger = rule_id in test_case.expected_rules
                    
                    print(f"  🎯 Evaluating rule: {rule_id}")
                    
                    # Use LLM to judge the result
                    result = self.evaluator.evaluate_test_case(
                        old_content=test_case.old_code,
                        new_content=test_case.new_code,
                        rule_name=rule_id,
                        should_trigger=should_trigger,
                        actual_findings=findings
                    )
                    
                    result['test_case_id'] = f"snippet_{i}"
                    result['test_case_name'] = f"Code snippet {i+1}"
                    all_results.append(result)
                    
                    # Store in collector
                    self.collector.collect_result(
                        test_case_id=f"snippet_{i}",
                        test_case_name=f"Code snippet {i+1}",
                        rule_name=rule_id,
                        expected_trigger=should_trigger,
                        actual_trigger=result['actual_trigger'],
                        verdict=result['verdict'],
                        correct=result['correct'],
                        error=result.get('error')
                    )
                    
                    verdict_emoji = "✅" if result['correct'] else "❌"
                    print(f"    {verdict_emoji} {result['verdict']}")
                    
            except Exception as e:
                print(f"  ❌ Error: {e}")
                # Add error results for all rules in this test case
                for rule_id in all_available_rules:
                    error_result = {
                        'test_case_id': f"snippet_{i}",
                        'test_case_name': f"Code snippet {i+1}",
                        'rule_name': rule_id,
                        'expected_trigger': rule_id in test_case.expected_rules,
                        'actual_trigger': False,
                        'verdict': 'ERROR',
                        'correct': False,
                        'error': str(e)
                    }
                    all_results.append(error_result)
                    
                    # Store in collector
                    self.collector.collect_result(
                        test_case_id=f"snippet_{i}",
                        test_case_name=f"Code snippet {i+1}",
                        rule_name=rule_id,
                        expected_trigger=rule_id in test_case.expected_rules,
                        actual_trigger=False,
                        verdict='ERROR',
                        correct=False,
                        error=str(e)
                    )
        
        # Calculate metrics
        execution_time = time.time() - start_time
        metrics = self.evaluator.calculate_metrics(all_results)
        
        # Save results
        print(f"💾 Storing results to {output_dir}...")
        self.collector.save_results(dataset_name, metrics)
        
        # Create summary
        summary = EvaluationSummary(
            dataset_name=dataset_name,
            total_tests=metrics['total_tests'],
            correct=metrics['correct'],
            success_rate=metrics['success_rate'],
            rule_performance=metrics['rule_performance'],
            execution_time=execution_time,
            results=all_results
        )
        
        # Display results
        self._display_summary(summary)
        
        print(f"🎉 Evaluation complete! Results saved to {output_dir}")
        return summary
    
    def _display_summary(self, summary: EvaluationSummary):
        """Display evaluation summary."""
        print(f"\n{'='*50}")
        print(f"EVALUATION SUMMARY: {summary.dataset_name}")
        print(f"{'='*50}")
        
        # Basic stats
        print(f"Total Tests: {summary.total_tests}")
        print(f"Correct: {summary.correct}")
        print(f"Success Rate: {summary.success_rate:.1%}")
        print(f"Execution Time: {summary.execution_time:.2f}s")
        
        # Rule performance
        if summary.rule_performance:
            print(f"\nRule Performance:")
            for rule_name, stats in summary.rule_performance.items():
                success_rate = stats['success_rate']
                print(f"  {rule_name}: {stats['correct']}/{stats['total']} ({success_rate:.1%})")
        
        # Show some failed tests
        failed_results = [r for r in summary.results if not r['correct']]
        if failed_results:
            print(f"\nFailed Tests ({len(failed_results)} total):")
            for result in failed_results[:3]:  # Show first 3
                print(f"  ❌ {result['test_case_name']} - {result['rule_name']}: {result['verdict']}")
        
        print(f"{'='*50}")