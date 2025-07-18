"""Console visualization for evaluation results."""

from typing import Any, Dict, List

from ..config import config
from ..types import AccuracyMetrics


class ConsoleVisualizer:
    """Displays evaluation results in the console with enhanced charts and formatting."""
    
    def display_summary(self, summary: Any):  # Keep as Any for flexibility
        """Display an evaluation summary with enhanced visuals."""
        print(f"\n{'='*70}")
        print(f"📊 EVALUATION SUMMARY: {summary.dataset_name}")
        print(f"{'='*70}")
        
        # Basic stats with visual indicators
        if summary.total_test_cases > 0:
            success_rate = summary.successful_runs/summary.total_test_cases*100
            avg_time = summary.total_execution_time/summary.total_test_cases
        else:
            success_rate = 0.0
            avg_time = 0.0
        
        print(f"🎯 Success Rate: {summary.successful_runs}/{summary.total_test_cases} "
              f"({success_rate:.1f}%) {self._get_success_indicator(success_rate)}")
        print(f"⏱️  Total Time: {summary.total_execution_time:.2f}s")
        print(f"⚡ Avg Time per Test: {avg_time:.2f}s")
        
        # Accuracy metrics with visual bars
        metrics = summary.accuracy_metrics
        print(f"\n📈 ACCURACY METRICS:")
        self._display_metric_bar("Precision", metrics['precision'])
        self._display_metric_bar("Recall", metrics['recall'])
        self._display_metric_bar("F1 Score", metrics['f1_score'])
        
        print(f"\n📊 CONFUSION MATRIX:")
        print(f"   True Positives:  {metrics['true_positives']:>3}")
        print(f"   False Positives: {metrics['false_positives']:>3}")
        print(f"   False Negatives: {metrics['false_negatives']:>3}")
        
        # Rule coverage with bar chart
        if summary.rule_coverage:
            print(f"\n🎯 RULE COVERAGE (Top {config.visualizer.max_rules_display}):")
            self._display_rule_coverage_chart(summary.rule_coverage)
        
        # Per-rule F1 scores
        rule_f1s = metrics.get('rule_f1_scores', {})
        if rule_f1s:
            print(f"\n📊 TOP PERFORMING RULES:")
            self._display_rule_performance(rule_f1s)
        
        # Failed tests
        if summary.failed_runs > 0:
            print(f"\n❌ FAILED TESTS ({summary.failed_runs} total):")
            failed_results = [r for r in summary.results if not r.success]
            for result in failed_results[:3]:  # Show first 3 failures
                print(f"   {result.test_case_name}: {result.error}")
            if len(failed_results) > 3:
                print(f"   ... and {len(failed_results) - 3} more failures")
        
        print(f"{'='*70}")
    
    def _get_success_indicator(self, rate: float) -> str:
        """Get a visual indicator for success rate."""
        if rate >= config.visualizer.success_rate_excellent: return "🟢"
        elif rate >= config.visualizer.success_rate_good: return "🟡"
        else: return "🔴"
    
    def _display_metric_bar(self, name: str, value: float, width: int = None):
        """Display a metric with a visual bar."""
        width = width or config.visualizer.name_width
        filled = int(value * width)
        bar = "█" * filled + "░" * (width - filled)
        print(f"   {name:10}: {bar} {value:.3f}")
    
    def _display_rule_coverage_chart(self, rule_coverage: Dict[str, int]):
        """Display rule coverage as a horizontal bar chart."""
        sorted_rules = sorted(rule_coverage.items(), key=lambda x: x[1], reverse=True)
        max_count = max(rule_coverage.values()) if rule_coverage else 1
        
        for rule_id, count in sorted_rules[:config.visualizer.max_rules_display]:
            bar_length = int((count / max_count) * config.visualizer.value_width)
            bar = "█" * bar_length + "░" * (config.visualizer.value_width - bar_length)
            rule_short = rule_id.split('_')[-1] if '_' in rule_id else rule_id
            print(f"   {rule_short[:20]:20} {bar} {count:>3}")
    
    def _display_rule_performance(self, rule_f1s: Dict[str, float]):
        """Display rule performance with F1 scores."""
        sorted_f1s = sorted(rule_f1s.items(), key=lambda x: x[1], reverse=True)
        for rule_id, f1 in sorted_f1s[:config.visualizer.max_performance_display]:
            rule_short = rule_id.split('_')[-1] if '_' in rule_id else rule_id
            bar_length = int(f1 * config.visualizer.bar_width)
            bar = "█" * bar_length + "░" * (config.visualizer.bar_width - bar_length)
            indicator = "🟢" if f1 >= config.visualizer.f1_score_excellent else "🟡" if f1 >= config.visualizer.f1_score_good else "🔴"
            print(f"   {rule_short[:20]:20} {bar} F1={f1:.3f} {indicator}")
    
    def display_detailed_results(self, summary: Any, max_results: int = None):  # Keep as Any for flexibility
        """Display detailed results for individual test cases."""
        print(f"\n📋 DETAILED RESULTS (showing first {max_results}):")
        print(f"{'-'*80}")
        
        for i, result in enumerate(summary.results[:max_results]):
            status_icon = "✅" if result.success else "❌"
            print(f"\n[{i+1:2}] {status_icon} {result.test_case_name}")
            print(f"     ID: {result.test_case_id}")
            print(f"     Time: {result.execution_time:.2f}s")
            
            if result.success:
                exp_count = len(result.expected_findings)
                act_count = len(result.actual_findings)
                
                # Visual comparison
                match_indicator = "🎯" if exp_count == act_count else "⚠️"
                print(f"     Expected: {exp_count:>2} | Actual: {act_count:>2} {match_indicator}")
                
                if result.actual_findings:
                    print(f"     Findings:")
                    for finding in result.actual_findings[:3]:  # Show first 3
                        confidence = finding.get('confidence', 'N/A')
                        print(f"       • Line {finding['startLine']:>3}: {finding['reason'][:50]}...")
                        print(f"         Rule: {finding['id']} (confidence: {confidence})")
                    if len(result.actual_findings) > 3:
                        print(f"       ... and {len(result.actual_findings) - 3} more findings")
            else:
                print(f"     ❌ Error: {result.error}")
        
        if len(summary.results) > max_results:
            print(f"\n... and {len(summary.results) - max_results} more results")
        
        print(f"{'-'*80}")
    
    def display_trending_metrics(self, historical_data: List[Dict]):
        """Display trending metrics over time (if historical data available)."""
        if not historical_data:
            return
            
        print(f"\n📈 PERFORMANCE TRENDS:")
        print(f"{'-'*50}")
        
        # Simple trend indicators
        if len(historical_data) >= 2:
            latest = historical_data[-1]
            previous = historical_data[-2]
            
            f1_trend = "📈" if latest['f1_score'] > previous['f1_score'] else "📉"
            time_trend = "⚡" if latest['avg_time'] < previous['avg_time'] else "🐌"
            
            print(f"F1 Score:  {latest['f1_score']:.3f} {f1_trend}")
            print(f"Avg Time:  {latest['avg_time']:.2f}s {time_trend}")
            print(f"Success:   {latest['success_rate']:.1f}%") 