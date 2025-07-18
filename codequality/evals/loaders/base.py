"""Base classes for dataset loading."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Dict, Any, Optional


@dataclass
class ExpectedFinding:
    """Expected finding from a rule."""
    rule_id: str
    line: int
    message: str
    confidence: float


@dataclass
class TestCaseMetadata:
    """Metadata for a test case."""
    tags: List[str]
    false_positive_risk: str
    notes: str


@dataclass
class TestCase:
    """A test case for evaluation."""
    id: str
    name: str
    description: str
    language: str
    difficulty: str
    category: str
    old_code: str
    new_code: str
    file_path: str
    expected_findings: List[ExpectedFinding]
    metadata: TestCaseMetadata
    
    # For backward compatibility
    @property
    def expected_rules(self) -> List[str]:
        """Get expected rule IDs for backward compatibility."""
        return [finding.rule_id for finding in self.expected_findings]


@dataclass
class DatasetMetadata:
    """Metadata for a dataset."""
    total_test_cases: int
    languages: List[str]
    rules_covered: int
    expected_accuracy: str
    expected_false_positives: str
    notes: str


@dataclass 
class Dataset:
    """A collection of test cases."""
    name: str
    version: str
    description: str
    difficulty: str
    metadata: DatasetMetadata
    test_cases: List[TestCase]


class DatasetLoader(ABC):
    """Abstract base class for loading datasets."""
    
    @abstractmethod
    def load_dataset(self, source: str) -> Dataset:
        """Load a dataset from the specified source."""
        pass
    
    @abstractmethod
    def list_available_datasets(self) -> List[str]:
        """List all available datasets."""
        pass