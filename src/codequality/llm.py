from typing import Optional
from config import USE_BEDROCK, BEDROCK_MODEL_ID, ANTHROPIC_API_KEY

import anthropic

try:
    import boto3
    from botocore.exceptions import ClientError

    BEDROCK_AVAILABLE = True
except ImportError:
    BEDROCK_AVAILABLE = False

from .code_types import LLMCallOptions, LLMResponse


class LLMClient:
    def __init__(self, model_id: str = "claude-sonnet-4-20250514"):
        self._client = None
        self.model_id = model_id

    @property
    def client(self):
        if self._client is None:
            self._client = anthropic.Anthropic()
        return self._client

    def call_llm(
        self, prompt: str, options: Optional[LLMCallOptions] = None
    ) -> LLMResponse:
        if options is None:
            options = LLMCallOptions()

        try:
            response = self.client.messages.create(
                model=self.model_id,
                max_tokens=options.max_tokens,
                temperature=options.temperature,
                top_p=options.top_p,
                messages=[{"role": "user", "content": prompt}],
            )

            content = ""
            if response.content and len(response.content) > 0:
                content_block = response.content[0]
                content = getattr(content_block, "text", "")

            usage = None
            if response.usage:
                usage = {
                    "inputTokens": response.usage.input_tokens,
                    "outputTokens": response.usage.output_tokens,
                }

            return LLMResponse(content=content, usage=usage)

        except anthropic.APIError as error:
            print(f"Anthropic API call failed: {error}")
            raise Exception(f"Anthropic API call failed: {error}")
        except Exception as error:
            print(f"LLM call failed: {error}")
            raise Exception(f"LLM call failed: {error}")


class BedrockLLMClient:
    def __init__(self, model_id: str = None, region: str = None):
        if not BEDROCK_AVAILABLE:
            raise ImportError("boto3 not available. Install with: pip install boto3")
        self._client = None

        # Use model-specific configuration like the team's implementation
        self.model_key = model_id or BEDROCK_MODEL_ID
        self.bedrock_config = self._get_bedrock_config(self.model_key)
        self.region = region or self.bedrock_config["awsRegion"]

    def _get_bedrock_config(self, model_key: str):
        """Get Bedrock configuration based on model key, matching team's implementation"""
        if model_key == "claude-3-5-sonnet":
            return {
                "awsRegion": "eu-central-1",
                "modelId": "eu.anthropic.claude-3-5-sonnet-20240620-v1:0",
                "anthropicVersion": "bedrock-2023-05-31",
            }
        elif model_key == "claude-3-5-sonnet-v2":
            return {
                "awsRegion": "us-east-1",
                "modelId": "us.anthropic.claude-3-5-sonnet-20241022-v2:0",
                "anthropicVersion": "bedrock-2023-05-31",
            }
        elif model_key == "claude-3-7-sonnet":
            return {
                "awsRegion": "us-east-1",
                "modelId": "us.anthropic.claude-3-7-sonnet-20250219-v1:0",
                "anthropicVersion": "bedrock-2023-05-31",
            }
        elif model_key == "claude-4-0-sonnet":
            return {
                "awsRegion": "us-east-1",
                "modelId": "us.anthropic.claude-sonnet-4-20250514-v1:0",
                "anthropicVersion": "bedrock-2023-05-31",
            }
        elif model_key == "claude-3-5-haiku":
            return {
                "awsRegion": "us-east-1",
                "modelId": "us.anthropic.claude-3-5-haiku-20241022-v1:0",
                "anthropicVersion": "bedrock-2023-05-31",
            }
        else:
            # Fallback: treat as direct model ID
            return {
                "awsRegion": "us-east-1",
                "modelId": model_key,
                "anthropicVersion": "bedrock-2023-05-31",
            }

    @property
    def client(self):
        if self._client is None:
            self._client = boto3.client("bedrock-runtime", region_name=self.region)
        return self._client

    def _supports_prompt_caching(self) -> bool:
        """Check if the current model supports prompt caching.

        Note: We've optimized caching by putting code in the cacheable part
        and rules in the dynamic part. This improves efficiency because:
        - Same code is analyzed by multiple rules (code cached once, reused for each rule)
        - Cache hit rate is higher since code changes less frequently than rules rotate
        """
        supported_models = ["claude-3-7-sonnet", "claude-4-0-sonnet"]
        return self.model_key in supported_models

    def call_llm(
        self,
        cacheable_parts: list,
        options: Optional[LLMCallOptions] = None,
    ) -> LLMResponse:
        if options is None:
            options = LLMCallOptions()

        try:
            if not cacheable_parts:
                raise ValueError("cacheable_parts is required and cannot be empty")

            # Build conversation with prompt caching
            if self._supports_prompt_caching():
                # Multi-level caching: insert cache points between each part
                content = []
                for i, part in enumerate(cacheable_parts):
                    content.append({"text": part})
                    # Add cache point after each part except the last
                    if i < len(cacheable_parts) - 1:
                        content.append({"cachePoint": {"type": "default"}})
            else:
                # Fallback: combine all parts into single content block
                content = [{"text": "".join(cacheable_parts)}]

            conversation = [
                {
                    "role": "user",
                    "content": content,
                }
            ]

            # Use the proper model ID from bedrock config
            response = self.client.converse(
                modelId=self.bedrock_config["modelId"],
                messages=conversation,
                inferenceConfig={
                    "maxTokens": options.max_tokens,
                    "temperature": options.temperature,
                    "topP": options.top_p,
                },
            )

            content = response["output"]["message"]["content"][0]["text"]

            usage = None
            if "usage" in response:
                usage = {
                    "inputTokens": response["usage"].get("inputTokens", 0),
                    "outputTokens": response["usage"].get("outputTokens", 0),
                    "cacheReadInputTokens": response["usage"].get(
                        "cacheReadInputTokens", 0
                    ),
                    "cacheWriteInputTokens": response["usage"].get(
                        "cacheWriteInputTokens", 0
                    ),
                }

                # Log cache performance for monitoring
                cache_read = usage["cacheReadInputTokens"]
                cache_write = usage["cacheWriteInputTokens"]
                if cache_read > 0:
                    print(f"Cache HIT: {cache_read} tokens read from cache")
                if cache_write > 0:
                    print(f"Cache WRITE: {cache_write} tokens written to cache")

            return LLMResponse(content=content, usage=usage)

        except ClientError as error:
            print(f"Bedrock API call failed: {error}")
            raise Exception(f"Bedrock API call failed: {error}")
        except Exception as error:
            print(f"LLM call failed: {error}")
            raise Exception(f"LLM call failed: {error}")


class UnifiedLLMClient:
    def __init__(self):
        self.bedrock_clients = {}  # Cache clients by model
        self.anthropic_clients = {}  # Cache clients by model
        self.use_bedrock = USE_BEDROCK and BEDROCK_AVAILABLE

    def _get_model_for_complexity(self, complexity: str) -> str:
        """Get appropriate model based on complexity."""
        complexity = complexity.lower()

        if self.use_bedrock:
            return "claude-3-5-haiku" if complexity == "simple" else "claude-4-0-sonnet"
        else:
            return (
                "claude-3-5-haiku-20241022"
                if complexity == "simple"
                else "claude-sonnet-4-20250514"
            )

    def call_llm(
        self,
        cacheable_parts: list,
        complexity: str = "simple",
        options: Optional[LLMCallOptions] = None,
    ) -> LLMResponse:
        if not cacheable_parts:
            raise ValueError("cacheable_parts is required and cannot be empty")

        model_id = self._get_model_for_complexity(complexity)
        if self.use_bedrock:
            try:
                if model_id not in self.bedrock_clients:
                    self.bedrock_clients[model_id] = BedrockLLMClient(model_id=model_id)
                return self.bedrock_clients[model_id].call_llm(cacheable_parts, options)
            except Exception as e:
                if "credentials" in str(e).lower():
                    print(f"Bedrock credentials error, falling back to Anthropic: {e}")
                    self.use_bedrock = False
                else:
                    raise

        if not ANTHROPIC_API_KEY:
            raise Exception(
                "No LLM provider available: Bedrock failed and ANTHROPIC_API_KEY not set"
            )

        if model_id not in self.anthropic_clients:
            self.anthropic_clients[model_id] = LLMClient(model_id=model_id)
        # Anthropic client doesn't support caching, so combine all parts
        full_prompt = "".join(cacheable_parts)
        return self.anthropic_clients[model_id].call_llm(full_prompt, options)


def analyze_cache_performance(response: "LLMResponse") -> dict:
    """Analyze cache performance from LLM response."""
    if not response.usage:
        return {"cache_hit": False, "cache_efficiency": 0.0}

    cache_read = response.usage.get("cacheReadInputTokens", 0)
    cache_write = response.usage.get("cacheWriteInputTokens", 0)
    total_input = response.usage.get("inputTokens", 0)

    cache_hit = cache_read > 0
    cache_efficiency = cache_read / total_input if total_input > 0 else 0.0

    return {
        "cache_hit": cache_hit,
        "cache_read_tokens": cache_read,
        "cache_write_tokens": cache_write,
        "total_input_tokens": total_input,
        "cache_efficiency": cache_efficiency,  # Percentage of tokens served from cache
    }


llm_client = UnifiedLLMClient()
