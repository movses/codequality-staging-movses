from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Rule:
    """Represents a code quality rule."""

    id: str
    title: str
    task: str
    enabled: bool = True
    complexity: str = "simple"  # "simple" or "advanced"
    priority: int = 1  # Priority from 1 (lowest) to 10 (highest)
    confidence_threshold: float = 0.7  # Minimum confidence for findings


@dataclass
class Finding:
    """Represents a code quality finding/issue."""

    line: int
    rule: str
    msg: str
    reasoning: Optional[str] = None
    confidence: Optional[float] = None


@dataclass
class CodequalityFinding:
    """Represents a code quality finding for API response."""

    id: str
    message: str
    startLine: int
    startColumn: int
    endColumn: int
    snippet: str
    reasoning: Optional[str] = None
    confidence: Optional[float] = None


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
    priority: int = 1
    error: Optional[str] = None
    llm_detected_violation: Optional[bool] = None  # Raw violation field from LLM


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
