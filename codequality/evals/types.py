"""Type definitions for the evaluation framework."""

from typing import TypedDict, List, Dict, Any, Union
from dataclasses import dataclass


class FindingDict(TypedDict):
    """Type for finding dictionaries."""
    id: str
    startLine: int
    reason: str
    confidence: float


class ExpectedFindingDict(TypedDict):
    """Type for expected finding dictionaries."""
    rule_id: str
    line: int
    message: str
    confidence: float


class TestCaseDict(TypedDict):
    """Type for test case dictionaries."""
    id: str
    name: str
    description: str
    old_code: str
    new_code: str
    file_path: str
    expected_findings: List[ExpectedFindingDict]
    metadata: Dict[str, Any]


class DatasetDict(TypedDict):
    """Type for dataset dictionaries."""
    name: str
    version: str
    description: str
    test_cases: List[TestCaseDict]
    metadata: Dict[str, Any]


class EvaluationResult(TypedDict):
    """Type for evaluation results."""
    test_case_id: str
    test_case_name: str
    expected_findings: List[ExpectedFindingDict]
    actual_findings: List[FindingDict]
    execution_time: float
    success: bool
    error: Union[str, None]


class AccuracyMetrics(TypedDict):
    """Type for accuracy metrics."""
    precision: float
    recall: float
    f1_score: float
    true_positives: int
    false_positives: int
    false_negatives: int
    rule_f1_scores: Dict[str, float]
    num_rules_tested: int


class RulePerformance(TypedDict):
    """Type for rule performance metrics."""
    test_cases: int
    true_positives: int
    false_positives: int
    false_negatives: int
    total_expected: int
    total_found: int
    precision: float
    recall: float
    f1_score: float