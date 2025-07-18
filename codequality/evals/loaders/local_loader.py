"""Local dataset loader for JSON files."""

import json
from pathlib import Path
from typing import List, Dict, Any

from .base import DatasetLoader, Dataset, TestCase, ExpectedFinding, TestCaseMetadata, DatasetMetadata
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
            
            # Parse dataset metadata (new format)
            metadata_raw = dataset_info.get("metadata", {})
            if metadata_raw:
                # New rich format
                metadata = DatasetMetadata(
                    total_test_cases=metadata_raw.get("total_test_cases", len(test_cases_data)),
                    languages=metadata_raw.get("languages", []),
                    rules_covered=metadata_raw.get("rules_covered", 0),
                    expected_accuracy=metadata_raw.get("expected_accuracy", "Unknown"),
                    expected_false_positives=metadata_raw.get("expected_false_positives", "Unknown"),
                    notes=metadata_raw.get("notes", "")
                )
            else:
                # Legacy format - create minimal metadata
                metadata = DatasetMetadata(
                    total_test_cases=len(test_cases_data),
                    languages=["javascript"],  # Default assumption
                    rules_covered=12,  # All rules
                    expected_accuracy="Unknown",
                    expected_false_positives="Unknown",
                    notes="Legacy format dataset"
                )
            
            # Convert test cases
            test_cases = []
            for i, case_data in enumerate(test_cases_data):
                if self._is_rich_format(case_data):
                    # New rich format
                    test_case = self._parse_rich_test_case(case_data)
                else:
                    # Legacy format
                    test_case = self._parse_legacy_test_case(case_data, i)
                test_cases.append(test_case)
            
            dataset = Dataset(
                name=dataset_info.get("name", Path(source_name).stem),
                version=dataset_info.get("version", "1.0.0"),
                description=dataset_info.get("description", f"Dataset from {source_name}"),
                difficulty=dataset_info.get("difficulty", "mixed"),
                metadata=metadata,
                test_cases=test_cases
            )
            
            return dataset
            
        except KeyError as e:
            raise ValueError(f"Missing required field in dataset: {e}")
        except Exception as e:
            raise RuntimeError(f"Failed to parse dataset data: {e}")
    
    def _is_rich_format(self, case_data: Dict[str, Any]) -> bool:
        """Check if test case uses rich format."""
        rich_fields = ["id", "name", "description", "language", "difficulty", "category", "expected_findings", "metadata"]
        return any(field in case_data for field in rich_fields[:4])  # Check first 4 required fields
    
    def _parse_rich_test_case(self, case_data: Dict[str, Any]) -> TestCase:
        """Parse a rich format test case."""
        # Parse expected findings
        expected_findings = []
        for finding_data in case_data.get("expected_findings", []):
            finding = ExpectedFinding(
                rule_id=finding_data["rule_id"],
                line=finding_data["line"],
                message=finding_data["message"],
                confidence=finding_data["confidence"]
            )
            expected_findings.append(finding)
        
        # Parse metadata
        metadata_raw = case_data.get("metadata", {})
        metadata = TestCaseMetadata(
            tags=metadata_raw.get("tags", []),
            false_positive_risk=metadata_raw.get("false_positive_risk", "unknown"),
            notes=metadata_raw.get("notes", "")
        )
        
        return TestCase(
            id=case_data["id"],
            name=case_data["name"],
            description=case_data["description"],
            language=case_data["language"],
            difficulty=case_data["difficulty"],
            category=case_data["category"],
            old_code=case_data["old_code"],
            new_code=case_data["new_code"],
            file_path=case_data["file_path"],
            expected_findings=expected_findings,
            metadata=metadata
        )
    
    def _parse_legacy_test_case(self, case_data: Dict[str, Any], index: int) -> TestCase:
        """Parse a legacy format test case."""
        # Convert expected_rules to expected_findings
        expected_findings = []
        for rule_id in case_data.get("expected_rules", []):
            finding = ExpectedFinding(
                rule_id=rule_id,
                line=1,  # Default line
                message=f"Rule {rule_id} should trigger",
                confidence=0.8  # Default confidence
            )
            expected_findings.append(finding)
        
        # Create minimal metadata
        metadata = TestCaseMetadata(
            tags=["legacy"],
            false_positive_risk="unknown",
            notes="Converted from legacy format"
        )
        
        return TestCase(
            id=f"legacy_{index}",
            name=f"Legacy test case {index}",
            description=f"Legacy test case {index}",
            language="javascript",  # Default assumption
            difficulty="unknown",
            category="legacy",
            old_code=case_data["old_code"],
            new_code=case_data["new_code"],
            file_path=f"legacy_{index}.js",
            expected_findings=expected_findings,
            metadata=metadata
        )