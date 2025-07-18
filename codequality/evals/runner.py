"""Evaluation runner for AI-powered code quality analysis."""

import time
from typing import List
from dataclasses import dataclass

from .loaders.local_loader import LocalDatasetLoader
from .evaluators.accuracy import AccuracyEvaluator
from .collectors.results_collector import ResultsCollector
from ..pr_analysis import analyze_pr
from .config import config


@dataclass
class EvaluationSummary:
    """Summary of evaluation results."""
    dataset_name: str
    total_test_cases: int
    successful_runs: int
    failed_runs: int
    total_execution_time: float
    accuracy_metrics: dict
    rule_coverage: dict
    results: List[object]


class EvalRunner:
    """Main evaluation runner that orchestrates the entire evaluation process."""
    
    def __init__(self):
        self.loader = LocalDatasetLoader()
        
        self.evaluator = AccuracyEvaluator()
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
        
        # Show progress
        print(f"📊 Running {len(dataset.test_cases)} test cases...")
        
        # Run evaluations
        results = []
        total_time = 0
        successful_runs = 0
        
        for i, test_case in enumerate(dataset.test_cases):
            print(f"🔍 Running test {i+1}/{len(dataset.test_cases)}: {test_case.name}")
            
            start_time = time.time()
            try:
                # Run AI analysis
                findings = analyze_pr(
                    file_path=f"test_{test_case.id}.py",  # Mock file path
                    old_content=test_case.old_code,
                    new_content=test_case.new_code
                )
                
                execution_time = time.time() - start_time
                total_time += execution_time
                
                # Create result
                result = {
                    'test_case_id': test_case.id,
                    'test_case_name': test_case.name,
                    'expected_findings': [f.__dict__ for f in test_case.expected_findings],
                    'actual_findings': findings,
                    'execution_time': execution_time,
                    'success': True,
                    'error': None
                }
                
                successful_runs += 1
                print(f"  ✅ Found {len(findings)} findings in {execution_time:.2f}s")
                
            except Exception as e:
                execution_time = time.time() - start_time
                total_time += execution_time
                
                result = {
                    'test_case_id': test_case.id,
                    'test_case_name': test_case.name,
                    'expected_findings': [f.__dict__ for f in test_case.expected_findings],
                    'actual_findings': [],
                    'execution_time': execution_time,
                    'success': False,
                    'error': str(e)
                }
                
                print(f"  ❌ Failed: {str(e)}")
            
            results.append(result)
        
        # Calculate accuracy metrics
        print("📊 Calculating accuracy metrics...")
        # Convert results to objects with attributes
        result_objects = [type('Result', (), result) for result in results]
        accuracy_metrics = self.evaluator.calculate_metrics(result_objects)
        
        # Calculate rule coverage
        rule_coverage = {}
        for result in results:
            if result['success']:
                for finding in result['actual_findings']:
                    rule_id = finding.get('id', 'unknown')
                    rule_coverage[rule_id] = rule_coverage.get(rule_id, 0) + 1
        
        # Store results
        print(f"💾 Storing results to {output_dir}...")
        # Add results to collector
        for result in results:
            self.collector.collect_result(
                test_case_id=result['test_case_id'],
                test_case_name=result['test_case_name'],
                expected_findings=result['expected_findings'],
                actual_findings=result['actual_findings'],
                execution_time=result['execution_time'],
                success=result['success'],
                error=result.get('error')
            )
        # Save summary with accuracy metrics
        self.collector.save_summary(dataset_name, accuracy_metrics)
        
        # Create summary
        summary = EvaluationSummary(
            dataset_name=dataset_name,
            total_test_cases=len(dataset.test_cases),
            successful_runs=successful_runs,
            failed_runs=len(dataset.test_cases) - successful_runs,
            total_execution_time=total_time,
            accuracy_metrics=accuracy_metrics,
            rule_coverage=rule_coverage,
            results=result_objects  # Use the already converted objects
        )
        
        # Display results
        self._display_summary(summary)
        
        print(f"🎉 Evaluation complete! Results saved to {output_dir}")
        return summary
    
    def _display_summary(self, summary: EvaluationSummary):
        """Display evaluation summary with simple formatting."""
        print(f"\n{'='*50}")
        print(f"EVALUATION SUMMARY: {summary.dataset_name}")
        print(f"{'='*50}")
        
        # Basic stats
        success_rate = summary.successful_runs / summary.total_test_cases * 100 if summary.total_test_cases > 0 else 0
        avg_time = summary.total_execution_time / summary.total_test_cases if summary.total_test_cases > 0 else 0
        
        print(f"Success Rate: {summary.successful_runs}/{summary.total_test_cases} ({success_rate:.1f}%)")
        print(f"Total Time: {summary.total_execution_time:.2f}s")
        print(f"Avg Time per Test: {avg_time:.2f}s")
        
        # Accuracy metrics
        metrics = summary.accuracy_metrics
        print(f"\nAccuracy Metrics:")
        print(f"  Precision: {metrics['precision']:.3f}")
        print(f"  Recall: {metrics['recall']:.3f}")
        print(f"  F1 Score: {metrics['f1_score']:.3f}")
        
        print(f"\nConfusion Matrix:")
        print(f"  True Positives: {metrics['true_positives']}")
        print(f"  False Positives: {metrics['false_positives']}")
        print(f"  False Negatives: {metrics['false_negatives']}")
        
        # Rule coverage
        if summary.rule_coverage:
            print(f"\nRule Coverage:")
            for rule_id, count in sorted(summary.rule_coverage.items(), key=lambda x: x[1], reverse=True)[:5]:
                print(f"  {rule_id}: {count} cases")
        
        # Failed tests
        if summary.failed_runs > 0:
            print(f"\nFailed Tests ({summary.failed_runs} total):")
            failed_results = [r for r in summary.results if not r.success]
            for result in failed_results[:3]:
                print(f"  {result.test_case_name}: {result.error}")
        
        print(f"{'='*50}")


def main():
    """CLI entry point for running evaluations."""
    import sys
    
    # Parse command line arguments
    dataset_name = sys.argv[1] if len(sys.argv) > 1 else "sample_dataset"
    
    # Run evaluation
    runner = EvalRunner()
    summary = runner.run_evaluation(dataset_name)
    
    return summary


if __name__ == "__main__":
    main() 