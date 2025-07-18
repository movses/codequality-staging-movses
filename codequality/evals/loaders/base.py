"""Base classes for dataset loading."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class TestCase:
    """A test case for evaluation."""
    old_code: str
    new_code: str
    expected_rules: List[str]  # List of rule IDs that should trigger


@dataclass 
class Dataset:
    """A collection of test cases."""
    name: str
    version: str
    description: str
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