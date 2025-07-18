"""Base classes for dataset loading."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class ExpectedFinding:
    """Expected finding for a test case."""
    rule_id: str
    line: int
    message: str
    confidence: float = 1.0  # 0.0 to 1.0


@dataclass
class TestCase:
    """A single test case for evaluation."""
    id: str
    name: str
    description: str
    old_code: str
    new_code: str
    file_path: str
    expected_findings: List[ExpectedFinding]
    metadata: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


@dataclass 
class Dataset:
    """A collection of test cases."""
    name: str
    version: str
    description: str
    test_cases: List[TestCase]
    metadata: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}
    
    def __len__(self):
        return len(self.test_cases)
    
    def filter_by_rule(self, rule_id: str) -> 'Dataset':
        """Filter test cases that expect findings for a specific rule."""
        filtered_cases = []
        for case in self.test_cases:
            if any(finding.rule_id == rule_id for finding in case.expected_findings):
                filtered_cases.append(case)
        
        return Dataset(
            name=f"{self.name}_filtered_{rule_id}",
            version=self.version,
            description=f"Filtered for rule {rule_id}",
            test_cases=filtered_cases,
            metadata=self.metadata.copy()
        )


class DatasetLoader(ABC):
    """Abstract base class for loading datasets from different sources."""
    
    @abstractmethod
    def load_dataset(self, source: str, **kwargs) -> Dataset:
        """Load a dataset from the specified source.
        
        Args:
            source: Source identifier (could be path, URL, CLI command, etc.)
            **kwargs: Additional parameters for loading
            
        Returns:
            Dataset: Loaded dataset
        """
        pass
    
    @abstractmethod
    def list_available_datasets(self) -> List[str]:
        """List all available datasets from this loader."""
        pass
    
    def validate_dataset(self, dataset: Dataset) -> List[str]:
        """Validate a dataset and return list of issues found."""
        issues = []
        
        if not dataset.test_cases:
            issues.append("Dataset contains no test cases")
            
        for i, case in enumerate(dataset.test_cases):
            if not case.id:
                issues.append(f"Test case {i} has no ID")
            if not case.name:
                issues.append(f"Test case {i} has no name")
            if not case.new_code:
                issues.append(f"Test case {case.id} has no new_code")
                
        return issues 