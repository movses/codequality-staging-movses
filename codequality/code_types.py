"""
Type definitions for the code quality analysis system.
"""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Rule:
    """Represents a code quality rule."""
    id: str
    title: str
    task: str
    enabled: bool = True


@dataclass
class Finding:
    """Represents a code quality finding/issue."""
    line: int
    rule: str
    msg: str


@dataclass
class CodequalityFinding:
    """Represents a code quality finding for API response."""
    id: str
    reason: str
    startLine: int
    startColumn: int
    endColumn: int
    snippet: str


@dataclass
class AnalysisRequest:
    """Request for code analysis."""
    file_path: str
    code: str
    rules: List[Rule]


@dataclass
class AnalysisResult:
    """Result of code analysis for a single rule."""
    file_path: str
    findings: List[Finding]
    rule_id: str
    error: Optional[str] = None


@dataclass
class BatchAnalysisOptions:
    """Options for batch analysis processing."""
    max_concurrency: int = 3
    timeout: Optional[int] = None
    retry_attempts: Optional[int] = None


@dataclass
class LLMCallOptions:
    """Options for LLM API calls."""
    max_tokens: int = 4096
    temperature: float = 0.1
    top_p: float = 0.9


@dataclass
class LLMResponse:
    """Response from LLM API call."""
    content: str
    usage: Optional[dict] = None 