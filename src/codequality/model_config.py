"""Model configuration for different rule complexities."""

from config import USE_BEDROCK, BEDROCK_MODEL_ID

# Model mapping based on rule complexity
MODEL_MAPPING = {
    "simple": {
        "anthropic": "claude-3-5-haiku-20241022",  # Cheapest and fast
        "bedrock": "claude-3-5-haiku"  # Maps to us.anthropic.claude-3-5-haiku-20241022-v1:0
    },
    "advanced": {
        "anthropic": "claude-sonnet-4-20250514",  # Smartest available
        "bedrock": "claude-4-0-sonnet"  # Maps to us.anthropic.claude-sonnet-4-20250514-v1:0
    }
}

def get_model_for_complexity(complexity: str) -> str:
    """Get the appropriate model based on rule complexity."""
    complexity = complexity.lower()
    if complexity not in MODEL_MAPPING:
        complexity = "simple"  # Default to simple
    
    provider = "bedrock" if USE_BEDROCK else "anthropic"
    
    # Allow override via BEDROCK_MODEL_ID for advanced rules
    if USE_BEDROCK and complexity == "advanced" and BEDROCK_MODEL_ID:
        return BEDROCK_MODEL_ID
    
    return MODEL_MAPPING[complexity][provider]