#!/usr/bin/env python3
"""Validation script for YAML test cases."""

import yaml
import sys
from pathlib import Path

def validate_yaml_file(yaml_file_path):
    """Validate a single YAML test case file."""
    errors = []
    warnings = []
    
    try:
        # Security check: prevent path traversal
        if '../' in str(yaml_file_path) or '..\\' in str(yaml_file_path):
            errors.append("Invalid file path")
            return errors, warnings
            
        with open(yaml_file_path, 'r', encoding='utf-8') as f:
            yaml_content = f.read()
        
        # Split by --- to handle multiple test cases in one file
        yaml_docs = yaml_content.split('\n---\n')
        
        for i, doc in enumerate(yaml_docs):
            if not doc.strip():
                continue
            
            try:
                test_data = yaml.safe_load(doc)
                if not test_data:
                    continue
                
                # Required fields
                required_fields = ['name', 'should_trigger', 'old_code', 'new_code']
                for field in required_fields:
                    if field not in test_data:
                        errors.append(f"Missing required field '{field}' in document {i+1}")
                    elif not test_data[field] and field != 'should_trigger':
                        errors.append(f"Empty '{field}' in document {i+1}")
                
                # Validate should_trigger field
                if 'should_trigger' in test_data:
                    if not isinstance(test_data['should_trigger'], bool):
                        errors.append(f"'should_trigger' must be boolean (true/false) in document {i+1}")
                
                # Validate supported_languages if present
                if 'supported_languages' in test_data:
                    if not isinstance(test_data['supported_languages'], list):
                        errors.append(f"'supported_languages' must be a list in document {i+1}")
                
                # Check for reasonable code lengths
                if 'old_code' in test_data and len(test_data['old_code'].strip()) < 5:
                    warnings.append(f"Very short old_code in document {i+1}")
                
                if 'new_code' in test_data and len(test_data['new_code'].strip()) < 5:
                    warnings.append(f"Very short new_code in document {i+1}")
                
                # Check name format
                if 'name' in test_data:
                    name = test_data['name']
                    if not name or len(name.strip()) < 3:
                        warnings.append(f"Very short test name in document {i+1}")
                
            except yaml.YAMLError as e:
                errors.append(f"YAML parsing error in document {i+1}: {e}")
                
    except Exception as e:
        errors.append(f"File reading error: {e}")
    
    return errors, warnings

def validate_all_yaml_files(datasets_dir='datasets'):
    """Validate all YAML test case files."""
    
    # Security check: prevent path traversal
    if '..' in datasets_dir or '~' in datasets_dir:
        print(f"❌ Invalid datasets directory: {datasets_dir}")
        return False
        
    datasets_path = Path(datasets_dir)
    
    if not datasets_path.exists():
        print(f"❌ Datasets directory {datasets_path} does not exist")
        return False
    
    total_files = 0
    valid_files = 0
    total_errors = 0
    total_warnings = 0
    
    print(f"🔍 Validating YAML files in {datasets_dir}")
    print("=" * 60)
    
    # Process each rule directory
    for rule_dir in datasets_path.iterdir():
        if not rule_dir.is_dir() or rule_dir.name.startswith('.') or not rule_dir.name.startswith('AIK_'):
            continue
            
        rule_id = rule_dir.name
        print(f"\n📂 Validating rule: {rule_id}")
        
        # Find all YAML files in this rule directory
        yaml_files = list(rule_dir.glob("*.yaml")) + list(rule_dir.glob("*.yml"))
        
        if not yaml_files:
            print(f"  ⚠️  No YAML files found in {rule_dir}")
            continue
        
        for yaml_file in yaml_files:
            total_files += 1
            errors, warnings = validate_yaml_file(yaml_file)
            
            if errors:
                print(f"  ❌ {yaml_file.name}: {len(errors)} errors")
                for error in errors[:3]:  # Show first 3 errors
                    print(f"     - {error}")
                if len(errors) > 3:
                    print(f"     - ... and {len(errors) - 3} more errors")
                total_errors += len(errors)
            else:
                print(f"  ✅ {yaml_file.name}: Valid")
                valid_files += 1
            
            if warnings:
                print(f"     ⚠️  {len(warnings)} warnings")
                for warning in warnings[:2]:  # Show first 2 warnings
                    print(f"        - {warning}")
                total_warnings += len(warnings)
    
    # Summary
    print("\n" + "=" * 60)
    print("VALIDATION SUMMARY")
    print("=" * 60)
    print(f"Total files: {total_files}")
    print(f"Valid files: {valid_files}")
    print(f"Invalid files: {total_files - valid_files}")
    print(f"Total errors: {total_errors}")
    print(f"Total warnings: {total_warnings}")
    
    if total_errors == 0:
        print("🎉 All YAML files are valid!")
        return True
    else:
        print("❌ Some YAML files have errors that need to be fixed")
        return False

def validate_test_coverage(datasets_dir='datasets'):
    """Check test coverage across rules."""
    
    # Security check: prevent path traversal
    if '..' in datasets_dir or '~' in datasets_dir:
        print(f"❌ Invalid datasets directory: {datasets_dir}")
        return
        
    datasets_path = Path(datasets_dir)
    
    print(f"\n📊 COVERAGE ANALYSIS")
    print("=" * 60)
    
    rule_counts = {}
    positive_tests = {}
    negative_tests = {}
    
    for rule_dir in datasets_path.iterdir():
        if not rule_dir.is_dir() or rule_dir.name.startswith('.') or not rule_dir.name.startswith('AIK_'):
            continue
            
        rule_id = rule_dir.name
        yaml_files = list(rule_dir.glob("*.yaml")) + list(rule_dir.glob("*.yml"))
        
        rule_counts[rule_id] = len(yaml_files)
        positive_tests[rule_id] = 0
        negative_tests[rule_id] = 0
        
        for yaml_file in yaml_files:
            try:
                # Security check: prevent path traversal
                if '../' in str(yaml_file) or '..\\' in str(yaml_file):
                    continue
                    
                with open(yaml_file, 'r', encoding='utf-8') as f:
                    yaml_content = f.read()
                
                yaml_docs = yaml_content.split('\n---\n')
                for doc in yaml_docs:
                    if not doc.strip():
                        continue
                    test_data = yaml.safe_load(doc)
                    if test_data and 'should_trigger' in test_data:
                        if test_data['should_trigger']:
                            positive_tests[rule_id] += 1
                        else:
                            negative_tests[rule_id] += 1
            except:
                continue
    
    print(f"{'Rule':<35} {'Files':<6} {'Pos':<4} {'Neg':<4} {'Status'}")
    print("-" * 60)
    
    for rule_id in sorted(rule_counts.keys()):
        files = rule_counts[rule_id]
        pos = positive_tests[rule_id]
        neg = negative_tests[rule_id]
        
        status = "✅"
        if files == 0:
            status = "❌ No tests"
        elif pos == 0:
            status = "⚠️  No positive"
        elif neg == 0:
            status = "⚠️  No negative"
        elif files < 3:
            status = "⚠️  Few tests"
        
        print(f"{rule_id:<35} {files:<6} {pos:<4} {neg:<4} {status}")
    
    total_files = sum(rule_counts.values())
    total_pos = sum(positive_tests.values())
    total_neg = sum(negative_tests.values())
    
    print("-" * 60)
    print(f"{'TOTAL':<35} {total_files:<6} {total_pos:<4} {total_neg:<4}")
    print(f"\nBalance: {total_pos/(total_pos+total_neg)*100:.1f}% positive, {total_neg/(total_pos+total_neg)*100:.1f}% negative")


if __name__ == '__main__':
    if '--help' in sys.argv or '-h' in sys.argv:
        print("Usage: python validate_yaml.py [datasets_dir] [--coverage]")
        print("  datasets_dir: Directory containing YAML test datasets (default: datasets)")
        print("  --coverage: Show test coverage analysis")
        sys.exit(0)
    
    # Parse arguments
    datasets_dir = 'datasets'
    show_coverage = '--coverage' in sys.argv
    
    # Get datasets_dir from non-flag arguments
    for arg in sys.argv[1:]:
        if not arg.startswith('--'):
            datasets_dir = arg
            break
    
    # Run validation
    is_valid = validate_all_yaml_files(datasets_dir)
    
    # Run coverage analysis if requested or if all valid
    if show_coverage or is_valid:
        validate_test_coverage(datasets_dir)
    
    sys.exit(0 if is_valid else 1)