#!/usr/bin/env python3
"""Test accuracy with all rules set to simple complexity."""

import os
import sys
import yaml
import subprocess
from pathlib import Path

def backup_and_modify_rules():
    """Backup rule files and set all to simple complexity."""
    rules_dir = Path("rules_codequality")
    modified_files = []
    
    for rule_file in rules_dir.glob("*.yaml"):
        with open(rule_file, 'r') as f:
            content = f.read()
            data = yaml.safe_load(content)
        
        # Check if we need to modify
        if 'rules' in data and len(data['rules']) > 0:
            rule = data['rules'][0]
            current_complexity = rule.get('complexity', 'simple')
            
            if current_complexity != 'simple':
                # Backup original content
                backup_file = rule_file.with_suffix('.yaml.bak')
                with open(backup_file, 'w') as f:
                    f.write(content)
                
                # Modify to simple
                rule['complexity'] = 'simple'
                with open(rule_file, 'w') as f:
                    yaml.dump(data, f, default_flow_style=False, sort_keys=False)
                
                modified_files.append((rule_file, backup_file))
                print(f"Modified {rule_file.name}: {current_complexity} -> simple")
    
    return modified_files

def restore_rules(modified_files):
    """Restore original rule files."""
    for rule_file, backup_file in modified_files:
        with open(backup_file, 'r') as f:
            content = f.read()
        with open(rule_file, 'w') as f:
            f.write(content)
        backup_file.unlink()
        print(f"Restored {rule_file.name}")

def run_evaluation():
    """Run the evaluation and capture results."""
    cmd = ["python", "codequality-evals/evaluate.py", "--workers", "10"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout, result.stderr, result.returncode

def main():
    print("=== Testing accuracy with all rules set to simple complexity ===\n")
    
    # Step 1: Backup and modify rules
    print("Step 1: Setting all rules to simple complexity...")
    modified_files = backup_and_modify_rules()
    print(f"Modified {len(modified_files)} rules\n")
    
    try:
        # Step 2: Run evaluation
        print("Step 2: Running evaluation with all simple rules...")
        stdout, stderr, returncode = run_evaluation()
        
        # Parse results for accuracy
        accuracy_line = None
        for line in stdout.split('\n'):
            if 'Overall accuracy:' in line:
                accuracy_line = line
                break
        
        if accuracy_line:
            print(f"\nResults with all simple rules:")
            print(accuracy_line)
        else:
            print("\nCould not find accuracy in output. Full output:")
            print(stdout[-2000:])  # Last 2000 chars
            
    finally:
        # Step 3: Restore original rules
        print("\nStep 3: Restoring original rule complexity...")
        restore_rules(modified_files)
        print("All rules restored to original state")
    
    # Step 4: Run evaluation with original complexity for comparison
    print("\n=== Running evaluation with original complexity for comparison ===")
    stdout, stderr, returncode = run_evaluation()
    
    accuracy_line = None
    for line in stdout.split('\n'):
        if 'Overall accuracy:' in line:
            accuracy_line = line
            break
    
    if accuracy_line:
        print(f"\nResults with original complexity:")
        print(accuracy_line)

if __name__ == "__main__":
    main()