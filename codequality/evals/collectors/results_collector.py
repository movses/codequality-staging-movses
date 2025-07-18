"""Simple results collector for storing AI service outputs."""

import json
from typing import List, Dict, Any
from pathlib import Path
from datetime import datetime

from ..config import config


class ResultsCollector:
    """Collects and stores JSON results from AI service evaluations."""
    
    def __init__(self, output_dir: str = None):
        """Initialize the collector.
        
        Args:
            output_dir: Directory to store results files
        """
        self.output_dir = Path(output_dir or config.collector.default_output_dir)
        try:
            self.output_dir.mkdir(exist_ok=True, parents=True)
        except OSError as e:
            raise RuntimeError(f"Failed to create output directory '{self.output_dir}': {e}")
        self.results = []
    
    def collect_result(self, test_case_id: str, test_case_name: str, 
                      expected_findings: List[Dict], actual_findings: List[Dict],
                      execution_time: float, success: bool, error: str = None):
        """Collect a result from a test case.
        
        Args:
            test_case_id: Unique identifier for the test case
            test_case_name: Human-readable name
            expected_findings: Expected findings from ground truth
            actual_findings: Actual findings from AI service
            execution_time: How long the analysis took
            success: Whether the analysis succeeded
            error: Error message if failed
        """
        result = {
            "test_case_id": test_case_id,
            "test_case_name": test_case_name,
            "timestamp": datetime.now().isoformat(),
            "execution_time": execution_time,
            "success": success,
            "expected_findings": expected_findings,
            "actual_findings": actual_findings,
            "expected_count": len(expected_findings),
            "actual_count": len(actual_findings),
            "error": error
        }
        
        self.results.append(result)
        
        # Also save individual result file
        result_file = self.output_dir / f"{test_case_id}_{datetime.now().strftime(config.collector.timestamp_format)}.json"
        try:
            with open(result_file, 'w') as f:
                json.dump(result, f, indent=config.collector.json_indent)
        except (OSError, IOError) as e:
            print(f"⚠️  Warning: Failed to save individual result file '{result_file}': {e}")
            # Don't raise here, as we still want to continue collecting results
    
    def save_summary(self, dataset_name: str, summary_stats: Dict[str, Any] = None):
        """Save a summary of all collected results.
        
        Args:
            dataset_name: Name of the dataset that was evaluated
            summary_stats: Optional summary statistics
        """
        summary = {
            "dataset_name": dataset_name,
            "evaluation_timestamp": datetime.now().isoformat(),
            "total_test_cases": len(self.results),
            "successful_runs": len([r for r in self.results if r["success"]]),
            "failed_runs": len([r for r in self.results if not r["success"]]),
            "total_execution_time": sum(r["execution_time"] for r in self.results),
            "avg_execution_time": sum(r["execution_time"] for r in self.results) / len(self.results) if self.results else 0,
            "summary_stats": summary_stats or {},
            "results": self.results
        }
        
        summary_file = self.output_dir / f"summary_{dataset_name}_{datetime.now().strftime(config.collector.timestamp_format)}.json"
        try:
            with open(summary_file, 'w') as f:
                json.dump(summary, f, indent=config.collector.json_indent)
            
            print(f"📄 Results saved to: {summary_file}")
            print(f"📁 Individual results in: {self.output_dir}")
            
            return str(summary_file)
        except (OSError, IOError) as e:
            raise RuntimeError(f"Failed to save summary file '{summary_file}': {e}")
    
    def get_results(self) -> List[Dict[str, Any]]:
        """Get all collected results."""
        return self.results
    
    def clear(self):
        """Clear collected results."""
        self.results = []
    
    def load_results_from_file(self, file_path: str) -> Dict[str, Any]:
        """Load previously saved results from a summary file."""
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"Results file not found: {file_path}")
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in results file '{file_path}': {e}")
        except (OSError, IOError) as e:
            raise RuntimeError(f"Failed to read results file '{file_path}': {e}")
    
    def get_latest_summary(self, dataset_name: str = None) -> str:
        """Get the path to the most recent summary file.
        
        Args:
            dataset_name: Optional dataset name to filter by
            
        Returns:
            Path to the latest summary file
        """
        pattern = f"summary_{dataset_name}_*.json" if dataset_name else "summary_*.json"
        summary_files = list(self.output_dir.glob(pattern))
        
        if not summary_files:
            raise FileNotFoundError(f"No summary files found matching pattern: {pattern}")
        
        # Sort by modification time, get latest
        latest_file = max(summary_files, key=lambda f: f.stat().st_mtime)
        return str(latest_file) 