"""
Codequality Evaluation System

This system evaluates the AI-powered code quality analysis by:
1. Loading datasets from local JSON files
2. Running the AI scanner on test cases
3. Collecting and analyzing results
4. Visualizing performance metrics and accuracy
"""

__version__ = "1.0.0"

from .runner import EvalRunner
from .loaders.base import DatasetLoader
from .evaluators.accuracy import AccuracyEvaluator
from .collectors.results_collector import ResultsCollector

__all__ = [
    'EvalRunner',
    'DatasetLoader', 
    'AccuracyEvaluator',
    'ResultsCollector'
] 