"""Code Quality Evaluation Framework.

This package provides tools for evaluating AI-powered code quality analysis systems.
It includes:
- Dataset loaders for various formats
- AI-powered evaluators using LLMs as judges  
- Result collectors and analysis tools
- Comprehensive evaluation runners

Usage:
    from codequality.evals import EvalRunner, LocalDatasetLoader, LLMJudge
"""

__version__ = "1.0.0"

from runner import EvalRunner
from loaders.base import DatasetLoader
from evaluators.judge import LLMJudge
from collectors.results_collector import ResultsCollector

__all__ = [
    'EvalRunner',
    'DatasetLoader', 
    'LLMJudge',
    'ResultsCollector'
] 