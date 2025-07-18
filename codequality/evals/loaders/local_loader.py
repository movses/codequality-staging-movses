"""Local dataset loader for JSON files."""

import json
from pathlib import Path
from typing import List, Dict, Any

from .base import DatasetLoader, Dataset, TestCase
from ..config import config


class LocalDatasetLoader(DatasetLoader):
    """Loads datasets from local JSON files."""
    
    def __init__(self, datasets_dir: str = None):
        """Initialize the local loader.
        
        Args:
            datasets_dir: Directory containing dataset JSON files
        """
        self.datasets_dir = Path(datasets_dir or config.loader.datasets_dir)
        self.datasets_dir.mkdir(exist_ok=True, parents=True)
        self._cached_dataset = None
    
    def list_available_datasets(self) -> List[str]:
        """List available datasets from JSON files."""
        if not self.datasets_dir.exists():
            return []
        
        datasets = []
        for json_file in self.datasets_dir.glob("*.json"):
            datasets.append(json_file.stem)
        
        return sorted(datasets)
    
    def load_dataset(self, source: str) -> Dataset:
        """Load a dataset from a local JSON file.
        
        Args:
            source: Dataset name (filename without .json extension)
            
        Returns:
            Dataset: Loaded dataset
        """
        # Return cached dataset if available
        if self._cached_dataset is not None:
            return self._cached_dataset
            
        # Handle both with and without .json extension
        if not source.endswith('.json'):
            source = f"{source}.json"
        
        file_path = self.datasets_dir / source
        
        if not file_path.exists():
            raise FileNotFoundError(f"Dataset file not found: {file_path}")
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in dataset file {file_path}: {e}")
        except Exception as e:
            raise RuntimeError(f"Failed to load dataset from {file_path}: {e}")
        
        return self._parse_dataset_data(data, source)
    
    def _parse_dataset_data(self, data: Dict[str, Any], source_name: str) -> Dataset:
        """Parse dataset data from JSON structure."""
        try:
            # Parse dataset metadata
            dataset_info = data.get("dataset", {})
            test_cases_data = data.get("test_cases", [])
            
            # Convert test cases
            test_cases = []
            for case_data in test_cases_data:
                test_case = TestCase(
                    old_code=case_data["old_code"],
                    new_code=case_data["new_code"],
                    expected_rules=case_data.get("expected_rules", [])
                )
                test_cases.append(test_case)
            
            dataset = Dataset(
                name=dataset_info.get("name", Path(source_name).stem),
                version=dataset_info.get("version", "1.0.0"),
                description=dataset_info.get("description", f"Dataset from {source_name}"),
                test_cases=test_cases
            )
            
            return dataset
            
        except KeyError as e:
            raise ValueError(f"Missing required field in dataset: {e}")
        except Exception as e:
            raise RuntimeError(f"Failed to parse dataset data: {e}")