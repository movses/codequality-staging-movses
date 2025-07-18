"""Local dataset loader for JSON files in the datasets directory."""

import json
from pathlib import Path
from typing import List, Dict, Any

from .base import DatasetLoader, Dataset, TestCase, ExpectedFinding
from ..config import config


class LocalDatasetLoader(DatasetLoader):
    """Loads datasets from local JSON files."""
    
    def __init__(self, datasets_dir: str = None):
        """Initialize the local loader.
        
        Args:
            datasets_dir: Directory containing dataset JSON files
        """
        self.datasets_dir = Path(datasets_dir or config.loader.datasets_dir)
        try:
            self.datasets_dir.mkdir(exist_ok=True, parents=True)
        except OSError as e:
            print(f"⚠️  Warning: Failed to create datasets directory '{self.datasets_dir}': {e}")
            # Don't fail initialization, as directory might already exist with read-only permissions
    
    def list_available_datasets(self) -> List[str]:
        """List available datasets from JSON files."""
        if not self.datasets_dir.exists():
            return []
        
        datasets = []
        for json_file in self.datasets_dir.glob("*.json"):
            datasets.append(json_file.stem)
        
        return sorted(datasets)
    
    def load_dataset(self, source: str, **kwargs) -> Dataset:
        """Load a dataset from a local JSON file.
        
        Args:
            source: Dataset name (filename without .json extension)
            **kwargs: Additional parameters (ignored for local loader)
            
        Returns:
            Dataset: Loaded dataset
        """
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
                expected_findings = []
                for finding_data in case_data.get("expected_findings", []):
                    expected_findings.append(ExpectedFinding(
                        rule_id=finding_data["rule_id"],
                        line=finding_data["line"],
                        message=finding_data.get("message", ""),
                        confidence=finding_data.get("confidence", 1.0)
                    ))
                
                test_case = TestCase(
                    id=case_data["id"],
                    name=case_data["name"],
                    description=case_data.get("description", ""),
                    old_code=case_data.get("old_code", ""),
                    new_code=case_data["new_code"],
                    file_path=case_data.get("file_path", "test.js"),
                    expected_findings=expected_findings,
                    metadata=case_data.get("metadata", {})
                )
                test_cases.append(test_case)
            
            dataset = Dataset(
                name=dataset_info.get("name", Path(source_name).stem),
                version=dataset_info.get("version", "1.0.0"),
                description=dataset_info.get("description", f"Dataset from {source_name}"),
                test_cases=test_cases,
                metadata=dataset_info.get("metadata", {})
            )
            
            # Validate the dataset
            issues = self.validate_dataset(dataset)
            if issues:
                print("⚠️  Dataset validation warnings:")
                for issue in issues:
                    print(f"  - {issue}")
            
            return dataset
            
        except KeyError as e:
            raise ValueError(f"Missing required field in dataset: {e}")
        except Exception as e:
            raise RuntimeError(f"Failed to parse dataset data: {e}")
    
    def get_dataset_info(self, dataset_name: str) -> Dict[str, Any]:
        """Get metadata about a dataset without loading all test cases."""
        file_path = self.datasets_dir / f"{dataset_name}.json"
        
        if not file_path.exists():
            raise FileNotFoundError(f"Dataset file not found: {file_path}")
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            dataset_info = data.get("dataset", {})
            test_cases_count = len(data.get("test_cases", []))
            
            return {
                "name": dataset_info.get("name", dataset_name),
                "version": dataset_info.get("version", "1.0.0"),
                "description": dataset_info.get("description", ""),
                "difficulty": dataset_info.get("difficulty", "unknown"),
                "total_test_cases": test_cases_count,
                "metadata": dataset_info.get("metadata", {})
            }
            
        except Exception as e:
            raise RuntimeError(f"Failed to get dataset info: {e}")
    
    def create_combined_dataset(self, dataset_names: List[str], 
                              combined_name: str = "combined_dataset") -> Dataset:
        """Combine multiple datasets into one.
        
        Args:
            dataset_names: List of dataset names to combine
            combined_name: Name for the combined dataset
            
        Returns:
            Dataset: Combined dataset
        """
        all_test_cases = []
        combined_metadata = {
            "source_datasets": [],
            "total_original_cases": 0
        }
        
        for dataset_name in dataset_names:
            dataset = self.load_dataset(dataset_name)
            all_test_cases.extend(dataset.test_cases)
            
            combined_metadata["source_datasets"].append({
                "name": dataset.name,
                "version": dataset.version,
                "test_cases": len(dataset.test_cases)
            })
            combined_metadata["total_original_cases"] += len(dataset.test_cases)
        
        return Dataset(
            name=combined_name,
            version="1.0.0",
            description=f"Combined dataset from: {', '.join(dataset_names)}",
            test_cases=all_test_cases,
            metadata=combined_metadata
        )
    
    def filter_dataset_by_language(self, dataset: Dataset, language: str) -> Dataset:
        """Filter dataset to only include test cases for a specific language."""
        filtered_cases = [
            case for case in dataset.test_cases
            if case.metadata.get("language", "").lower() == language.lower()
        ]
        
        return Dataset(
            name=f"{dataset.name}_filtered_{language}",
            version=dataset.version,
            description=f"{dataset.description} (filtered for {language})",
            test_cases=filtered_cases,
            metadata={
                **dataset.metadata,
                "filtered_by": "language",
                "filter_value": language,
                "original_count": len(dataset.test_cases),
                "filtered_count": len(filtered_cases)
            }
        )
    
    def filter_dataset_by_difficulty(self, dataset: Dataset, difficulty: str) -> Dataset:
        """Filter dataset to only include test cases of a specific difficulty."""
        filtered_cases = [
            case for case in dataset.test_cases
            if case.metadata.get("difficulty", "").lower() == difficulty.lower()
        ]
        
        return Dataset(
            name=f"{dataset.name}_filtered_{difficulty}",
            version=dataset.version,
            description=f"{dataset.description} (filtered for {difficulty} difficulty)",
            test_cases=filtered_cases,
            metadata={
                **dataset.metadata,
                "filtered_by": "difficulty",
                "filter_value": difficulty,
                "original_count": len(dataset.test_cases),
                "filtered_count": len(filtered_cases)
            }
        ) 