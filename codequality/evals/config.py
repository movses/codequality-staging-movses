"""Configuration module for evaluation framework."""

import os
from pathlib import Path
from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class EvaluatorConfig:
    """Configuration for accuracy evaluator."""
    line_tolerance: int = 1
    min_confidence_threshold: float = 0.0


@dataclass
class VisualizerConfig:
    """Configuration for console visualizer."""
    name_width: int = 30
    value_width: int = 40
    bar_width: int = 20
    max_results_display: int = 5
    max_rules_display: int = 10
    max_performance_display: int = 5
    success_rate_excellent: float = 90.0
    success_rate_good: float = 70.0
    f1_score_excellent: float = 0.9
    f1_score_good: float = 0.7


@dataclass
class CollectorConfig:
    """Configuration for results collector."""
    default_output_dir: str = "eval_results"
    timestamp_format: str = "%Y%m%d_%H%M%S"
    json_indent: int = 2


@dataclass
class LoaderConfig:
    """Configuration for dataset loaders."""
    default_dataset_name: str = "sample_dataset"
    datasets_dir: str = "datasets"


@dataclass
class RunnerConfig:
    """Configuration for evaluation runner."""
    default_dataset_name: str = "sample_dataset"
    default_output_dir: str = "eval_results"
    progress_update_interval: int = 10  # Update progress every N test cases


class Config:
    """Central configuration for the evaluation framework."""
    
    def __init__(self):
        # Load from environment variables with defaults
        self.evaluator = EvaluatorConfig(
            line_tolerance=int(os.getenv("EVAL_LINE_TOLERANCE", "1")),
            min_confidence_threshold=float(os.getenv("EVAL_MIN_CONFIDENCE", "0.0"))
        )
        
        self.visualizer = VisualizerConfig(
            name_width=int(os.getenv("EVAL_NAME_WIDTH", "30")),
            value_width=int(os.getenv("EVAL_VALUE_WIDTH", "40")),
            bar_width=int(os.getenv("EVAL_BAR_WIDTH", "20")),
            max_results_display=int(os.getenv("EVAL_MAX_RESULTS_DISPLAY", "5")),
            max_rules_display=int(os.getenv("EVAL_MAX_RULES_DISPLAY", "10")),
            max_performance_display=int(os.getenv("EVAL_MAX_PERFORMANCE_DISPLAY", "5")),
            success_rate_excellent=float(os.getenv("EVAL_SUCCESS_RATE_EXCELLENT", "90.0")),
            success_rate_good=float(os.getenv("EVAL_SUCCESS_RATE_GOOD", "70.0")),
            f1_score_excellent=float(os.getenv("EVAL_F1_SCORE_EXCELLENT", "0.9")),
            f1_score_good=float(os.getenv("EVAL_F1_SCORE_GOOD", "0.7"))
        )
        
        self.collector = CollectorConfig(
            default_output_dir=os.getenv("EVAL_OUTPUT_DIR", "eval_results"),
            timestamp_format=os.getenv("EVAL_TIMESTAMP_FORMAT", "%Y%m%d_%H%M%S"),
            json_indent=int(os.getenv("EVAL_JSON_INDENT", "2"))
        )
        
        self.loader = LoaderConfig(
            default_dataset_name=os.getenv("EVAL_DEFAULT_DATASET", "sample_dataset"),
            datasets_dir=os.getenv("EVAL_DATASETS_DIR", str(Path(__file__).parent / "datasets"))
        )
        
        self.runner = RunnerConfig(
            default_dataset_name=os.getenv("EVAL_DEFAULT_DATASET", "sample_dataset"),
            default_output_dir=os.getenv("EVAL_OUTPUT_DIR", "eval_results"),
            progress_update_interval=int(os.getenv("EVAL_PROGRESS_INTERVAL", "10"))
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary."""
        return {
            "evaluator": self.evaluator.__dict__,
            "visualizer": self.visualizer.__dict__,
            "collector": self.collector.__dict__,
            "loader": self.loader.__dict__,
            "runner": self.runner.__dict__
        }


# Global configuration instance
config = Config()