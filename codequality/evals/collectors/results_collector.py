"""Results collector for storing evaluation outputs."""

import json
from typing import List, Dict, Any
from pathlib import Path
from datetime import datetime

from ..config import config


class ResultsCollector:
    """Collects and stores evaluation results."""
    
    def __init__(self, output_dir: str = None):
        """Initialize the collector.
        
        Args:
            output_dir: Directory to store results files
        """
        self.output_dir = Path(output_dir or config.collector.default_output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True)
        self.results = []
    
    def collect_result(self, test_case_id: str, test_case_name: str, 
                      rule_name: str, expected_trigger: bool, 
                      actual_trigger: bool, verdict: str, 
                      correct: bool, error: str = None):
        """Collect a result from a test case.
        
        Args:
            test_case_id: ID of the test case
            test_case_name: Name of the test case
            rule_name: Name of the rule evaluated
            expected_trigger: Whether rule should have triggered
            actual_trigger: Whether rule actually triggered
            verdict: LLM verdict (CORRECT/INCORRECT/ERROR)
            correct: Whether the evaluation was correct
            error: Error message if any
        """
        result = {
            'test_case_id': test_case_id,
            'test_case_name': test_case_name,
            'rule_name': rule_name,
            'expected_trigger': expected_trigger,
            'actual_trigger': actual_trigger,
            'verdict': verdict,
            'correct': correct,
            'timestamp': datetime.now().isoformat()
        }
        
        if error:
            result['error'] = error
        
        self.results.append(result)
    
    def save_results(self, dataset_name: str, metrics: Dict[str, Any] = None):
        """Save collected results to JSON file.
        
        Args:
            dataset_name: Name of the dataset
            metrics: Optional metrics to include
        """
        timestamp = datetime.now().strftime(config.collector.timestamp_format)
        filename = f"evaluation_{dataset_name}_{timestamp}.json"
        filepath = self.output_dir / filename
        
        data = {
            'dataset_name': dataset_name,
            'timestamp': datetime.now().isoformat(),
            'results': self.results,
            'summary': {
                'total_results': len(self.results),
                'correct_results': sum(1 for r in self.results if r.get('correct', False))
            }
        }
        
        if metrics:
            data['metrics'] = metrics
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=config.collector.json_indent, ensure_ascii=False)
        
        print(f"📄 Results saved to: {filepath}")
        return filepath
    
    def get_results_summary(self) -> Dict[str, Any]:
        """Get a summary of collected results.
        
        Returns:
            Summary dict with basic statistics
        """
        if not self.results:
            return {'total': 0, 'correct': 0, 'success_rate': 0.0}
        
        correct_count = sum(1 for r in self.results if r.get('correct', False))
        total_count = len(self.results)
        
        return {
            'total': total_count,
            'correct': correct_count,
            'success_rate': correct_count / total_count if total_count > 0 else 0.0
        }