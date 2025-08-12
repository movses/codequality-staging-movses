"""File I/O and path utilities for code quality evaluations."""

import json
import yaml
from pathlib import Path
from typing import Optional, Dict, Any, List


# Security functions
def validate_path_security(file_path: str) -> bool:
    """Validate that a file path is secure (no path traversal)."""
    return not ('../' in str(file_path) or '..\\' in str(file_path))


def validate_directory_security(dir_path: str) -> Optional[Path]:
    """Validate directory path for security and existence."""
    if '..' in dir_path or '~' in dir_path:
        return None
    
    path = Path(dir_path)
    if not path.exists():
        return None
        
    return path


# JSON operations
def load_json_file(file_path: Path) -> Optional[Dict[Any, Any]]:
    """Load JSON from file with error handling."""
    if not validate_path_security(str(file_path)):
        print(f"  ⚠️  Invalid file path: {file_path}")
        return None
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ Error loading {file_path}: {e}")
        return None


def save_json_file(data: Dict[Any, Any], file_path: Path) -> bool:
    """Save data to JSON file with error handling."""
    if not validate_path_security(str(file_path)):
        print(f"  ⚠️  Invalid file path: {file_path}")
        return False
    try:
        # Ensure directory exists
        file_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        return True
    except Exception as e:
        print(f"❌ Error saving {file_path}: {e}")
        return False


# YAML operations
def load_yaml_content(yaml_content: str) -> List[Dict[Any, Any]]:
    """Parse YAML content that may contain multiple documents."""
    parsed_docs = []
    yaml_docs = yaml_content.split('\n---\n')
    
    for doc in yaml_docs:
        if not doc.strip():
            continue
        try:
            test_data = yaml.safe_load(doc)
            if test_data:
                parsed_docs.append(test_data)
        except yaml.YAMLError:
            continue  # Skip invalid YAML
    
    return parsed_docs


def load_yaml_file(file_path: Path) -> List[Dict[Any, Any]]:
    """Load and parse YAML file with security checks."""
    if not validate_path_security(str(file_path)):
        print(f"  ⚠️  Invalid file path: {file_path}")
        return []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            yaml_content = f.read()
        return load_yaml_content(yaml_content)
    except Exception:
        return []


def save_yaml_file(data: Dict[Any, Any], file_path: Path) -> bool:
    """Save data to YAML file."""
    try:
        file_path.parent.mkdir(parents=True, exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, default_flow_style=False, sort_keys=False)
        return True
    except Exception as e:
        print(f"❌ Error saving {file_path}: {e}")
        return False


# File discovery
def find_latest_result_file() -> Optional[Path]:
    """Find the most recent evaluation result file."""
    results_dir = Path('eval_results')
    if not results_dir.exists():
        return None
    
    json_files = list(results_dir.glob('evaluation_*.json'))
    if not json_files:
        return None
    
    # Sort by modification time, most recent first
    return max(json_files, key=lambda f: f.stat().st_mtime)


def discover_rule_directories(datasets_dir: str = 'datasets') -> List[Path]:
    """Discover all rule directories in the datasets directory."""
    datasets_path = validate_directory_security(datasets_dir)
    if not datasets_path:
        return []
    
    rule_dirs = []
    for rule_dir in datasets_path.iterdir():
        if (rule_dir.is_dir() and 
            not rule_dir.name.startswith('.') and 
            rule_dir.name.startswith('AIK_')):
            rule_dirs.append(rule_dir)
    
    return sorted(rule_dirs)


def find_yaml_files_in_directory(directory: Path) -> List[Path]:
    """Find all YAML files in a directory."""
    return list(directory.glob("*.yaml")) + list(directory.glob("*.yml"))


# For backward compatibility - used by evaluate.py imports
def validate_directory(datasets_dir: str) -> Optional[Path]:
    """Validate directory path for security (alias for backward compatibility)."""
    return validate_directory_security(datasets_dir)


def validate_file_path(file_path: Path) -> bool:
    """Validate file path for security (alias for backward compatibility)."""
    return validate_path_security(str(file_path))