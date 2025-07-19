"""Base classes for dataset loading."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Dict, Any, Optional


@dataclass
class TestCase:
    """A test case for evaluation."""
    name: str
    language: str
    old_code: str
    new_code: str
    expected_rules: List[str]


@dataclass 
class Dataset:
    """A collection of test cases."""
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