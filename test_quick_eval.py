#!/usr/bin/env python3
"""Quick evaluation test with first 3 test cases."""

from codequality.evals.runner import EvalRunner
from codequality.evals.loaders.local_loader import LocalDatasetLoader
from codequality.evals.evaluators.judge import LLMJudge
from codequality.evals.collectors.results_collector import ResultsCollector
import json

# Create a temporary dataset with just first 3 test cases
loader = LocalDatasetLoader()
dataset = loader.load_dataset('high_quality_unified')

# Create minimal dataset
mini_dataset = {
    "dataset": {
        "name": "quick_test_3",
        "version": "2.0.0",
        "description": "Quick test with 3 test cases",
        "difficulty": "mixed",
        "metadata": {
            "total_test_cases": 3,
            "languages": ["javascript", "python", "java"],
            "rules_covered": 3,
            "expected_accuracy": "80-90%",
            "expected_false_positives": "5-10%",
            "notes": "Quick test dataset"
        }
    },
    "test_cases": [
        # Convert first 3 test cases to dict format
        {
            "id": tc.id,
            "name": tc.name,
            "description": tc.description,
            "language": tc.language,
            "difficulty": tc.difficulty,
            "category": tc.category,
            "old_code": tc.old_code,
            "new_code": tc.new_code,
            "file_path": tc.file_path,
            "expected_findings": [
                {
                    "rule_id": ef.rule_id,
                    "line": ef.line,
                    "message": ef.message,
                    "confidence": ef.confidence
                }
                for ef in tc.expected_findings
            ],
            "metadata": {
                "tags": tc.metadata.tags,
                "false_positive_risk": tc.metadata.false_positive_risk,
                "notes": tc.metadata.notes
            }
        }
        for tc in dataset.test_cases[:3]
    ]
}

# Save mini dataset
with open('/Users/khachatur/Documents/aikido/lambda-sast/codequality/evals/datasets/quick_test_3.json', 'w') as f:
    json.dump(mini_dataset, f, indent=2)

print('✅ Created quick_test_3.json with 3 test cases')

# Run evaluation
print('🚀 Running quick evaluation...')
runner = EvalRunner()
summary = runner.run_evaluation('quick_test_3')

print('\n🎉 Quick evaluation completed!')
print(f'Results: {summary.correct}/{summary.total_tests} correct ({summary.success_rate:.1%})')