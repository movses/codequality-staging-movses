import os
from pathlib import Path

try:
    from dotenv import load_dotenv
    
    env_path = Path(__file__).parent / '.env'
    if env_path.exists():
        load_dotenv(env_path)
        if os.getenv('PYTHONPATH') is None:
            print(f"✓ Loaded .env from {env_path.name}")

except ImportError:
    pass

__version__ = "1.0.0"

from .analyzer import analyze_file, analyze_file_with_rule
from .pr_analysis import analyze_pr, run, get_changed_lines, format_finding, group_files_into_pairs, extract_relative_path
from .llm import llm_client, LLMClient
from .rules import RULES, get_enabled_rules, get_rule_by_id
from .prompt_builder import build_prompt
from .code_types import (
    Rule, Finding, AnalysisRequest, AnalysisResult,
    LLMCallOptions, LLMResponse
)

__all__ = [
    'analyze_file',
    'analyze_file_with_rule',
    'analyze_pr',
    'run',
    'get_changed_lines',
    'format_finding',
    'group_files_into_pairs',
    'extract_relative_path',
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
    'LLMCallOptions',
    'LLMResponse',
    'MAX_CONCURRENCY'
] 