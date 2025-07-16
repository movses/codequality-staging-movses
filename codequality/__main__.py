#!/usr/bin/env python3
"""
Command-line interface for the codequality module.
"""

import sys
import os
import json
from .pr_analysis import analyze_pr, log_info, log_error


def main():
    """Main entry point for the codequality module."""
    if len(sys.argv) < 2:
        print("Usage: python -m codequality <command> [args...]", file=sys.stderr)
        print("Commands:", file=sys.stderr)
        print("  analyze-pr <file_path> <old_content_file> <new_content_file>", file=sys.stderr)
        print("  analyze-pr-json <json_input>", file=sys.stderr)
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "analyze-pr":
        if len(sys.argv) != 5:
            print("Usage: python -m codequality analyze-pr <file_path> <old_content_file> <new_content_file>", file=sys.stderr)
            sys.exit(1)
        
        file_path = sys.argv[2]
        old_content_file = sys.argv[3]
        new_content_file = sys.argv[4]
        
        # Read old content
        old_content = ""
        if old_content_file and os.path.exists(old_content_file):
            with open(old_content_file, 'r') as f:
                old_content = f.read()
        
        # Read new content
        if not os.path.exists(new_content_file):
            log_error(f"New content file {new_content_file} does not exist")
            sys.exit(1)
        
        with open(new_content_file, 'r') as f:
            new_content = f.read()
        
        # Analyze and output results
        findings = analyze_pr(file_path, old_content, new_content)
        print(json.dumps(findings, indent=2))
    
    elif command == "analyze-pr-json":
        if len(sys.argv) != 3:
            print("Usage: python -m codequality analyze-pr-json <json_input>", file=sys.stderr)
            sys.exit(1)
        
        json_input = sys.argv[2]
        
        try:
            # Parse input JSON
            if json_input.startswith('{'):
                # Direct JSON string
                data = json.loads(json_input)
            else:
                # File path
                with open(json_input, 'r') as f:
                    data = json.load(f)
            
            file_path = data.get('file_path')
            old_content = data.get('old_content', '')
            new_content = data.get('new_content', '')
            
            if not file_path or not new_content:
                log_error("JSON input must contain 'file_path' and 'new_content'")
                sys.exit(1)
            
            # Analyze and output results
            findings = analyze_pr(file_path, old_content, new_content)
            print(json.dumps(findings, indent=2))
            
        except json.JSONDecodeError as e:
            log_error(f"Invalid JSON input: {e}")
            sys.exit(1)
        except FileNotFoundError:
            log_error(f"Input file not found: {json_input}")
            sys.exit(1)
    
    else:
        log_error(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == "__main__":
    main() 