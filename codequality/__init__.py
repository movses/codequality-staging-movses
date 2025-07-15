"""
Code Quality Analysis System - Python Implementation

This module provides LLM-powered code quality analysis using the Anthropic API and Claude models.
"""

import os
from pathlib import Path

# Load environment variables from .env file if it exists
try:
    from dotenv import load_dotenv
    
    # Look for .env file in the codequality directory
    env_path = Path(__file__).parent / '.env'
    if env_path.exists():
        load_dotenv(env_path)
        # Only print if running interactively
        if os.getenv('PYTHONPATH') is None:
            print(f"✓ Loaded .env from {env_path.name}")
    else:
        # Also check the project root
        root_env_path = Path(__file__).parent.parent / '.env'
        if root_env_path.exists():
            load_dotenv(root_env_path)
            if os.getenv('PYTHONPATH') is None:
                print(f"✓ Loaded .env from {root_env_path.name}")
except ImportError:
    # python-dotenv not installed, skip loading
    pass

__version__ = "1.0.0"

# Main exports
from .analyzer import analyze_file, analyze_file_with_rule, analyze_multiple_files
from .llm import llm_client, LLMClient
from .rules import RULES, get_enabled_rules, get_rule_by_id
from .prompt_builder import build_prompt
from .code_types import (
    Rule, Finding, AnalysisRequest, AnalysisResult, BatchAnalysisOptions,
    LLMCallOptions, LLMResponse
)

__all__ = [
    'analyze_file',
    'analyze_file_with_rule', 
    'analyze_multiple_files',
    'llm_client',
    'LLMClient',
    'RULES',
    'get_enabled_rules',
    'get_rule_by_id',
    'build_prompt',
    'Rule',
    'Finding',
    'AnalysisRequest',
    'AnalysisResult',
    'BatchAnalysisOptions',
    'LLMCallOptions',
    'LLMResponse'
] 