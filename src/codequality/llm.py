from typing import Optional
from config import USE_BEDROCK, BEDROCK_MODEL_ID, ANTHROPIC_API_KEY, APP_ENV
from logger import logger as LOG
import time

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

        content = ""
        usage = None
        try:
            response = self.client.messages.create(
                model=self.model_id,
                max_tokens=options.max_tokens,
                temperature=options.temperature,
                top_p=options.top_p,
                messages=[{"role": "user", "content": prompt}],
            )

            if response.content and len(response.content) > 0:
                content_block = response.content[0]
                content = getattr(content_block, "text", "")

            if response.usage:
                usage = {
                    "inputTokens": response.usage.input_tokens,
                    "outputTokens": response.usage.output_tokens,
                }

            return LLMResponse(content=content, usage=usage)

        except anthropic.APIError:
            # Let the exception bubble up naturally for Sentry
            raise
        except Exception:
            # Let the exception bubble up naturally for Sentry
            raise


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

        content = ""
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

                cache_read = usage["cacheReadInputTokens"]
                cache_write = usage["cacheWriteInputTokens"]

                if cache_read > 0:
                    print(f"Cache HIT: {cache_read} tokens read from cache")
                if cache_write > 0:
                    print(f"Cache WRITE: {cache_write} tokens written to cache")

            return LLMResponse(content=content, usage=usage)

        except ClientError:
            # Let the exception bubble up naturally for Sentry
            raise
        except Exception:
            # Let the exception bubble up naturally for Sentry
            raise


class UnifiedLLMClient:
    def __init__(self):
        self.bedrock_clients = {}  # Cache clients by model
        self.anthropic_clients = {}  # Cache clients by model
        self.use_bedrock = USE_BEDROCK and BEDROCK_AVAILABLE
        self.is_production = APP_ENV == "production"

        # Token tracking
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_cache_read_tokens = 0
        self.total_cache_write_tokens = 0
        self.total_calls = 0
        self.start_time = time.time()
        
        # Timing tracking
        self.total_llm_time = 0.0
        self.llm_call_times = []

    def _get_model(self) -> str:
        """Get the model to use for all LLM calls."""
        if self.use_bedrock:
            return "claude-4-0-sonnet"
        else:
            return "claude-sonnet-4-20250514"

    def print_timing_stats(self):
        """Print timing statistics for LLM calls."""
        if not self.llm_call_times:
            return
        
        import statistics
        
        print(f"\n⏱️  LLM TIMING STATISTICS:")
        print(f"  Total LLM calls: {len(self.llm_call_times)}")
        print(f"  Total LLM time: {self.total_llm_time:.2f}s")
        print(f"  Average per call: {statistics.mean(self.llm_call_times):.2f}s")
        print(f"  Min call time: {min(self.llm_call_times):.2f}s")
        print(f"  Max call time: {max(self.llm_call_times):.2f}s")
        if len(self.llm_call_times) > 1:
            print(f"  Median call time: {statistics.median(self.llm_call_times):.2f}s")
    
    def _track_tokens(self, response):
        """Track token usage from LLM response."""
        if response.usage:
            self.total_input_tokens += response.usage.get("inputTokens", 0)
            self.total_output_tokens += response.usage.get("outputTokens", 0)
            self.total_cache_read_tokens += response.usage.get("cacheReadInputTokens", 0)
            self.total_cache_write_tokens += response.usage.get("cacheWriteInputTokens", 0)

    def call_llm(
        self,
        cacheable_parts: list,
        options: Optional[LLMCallOptions] = None,
    ) -> LLMResponse:
        if not cacheable_parts:
            raise ValueError("cacheable_parts is required and cannot be empty")

        model_id = self._get_model()

        # Track call count
        self.total_calls += 1
        
        # Start timing
        llm_start = time.time()

        if self.use_bedrock:
            try:
                if model_id not in self.bedrock_clients:
                    self.bedrock_clients[model_id] = BedrockLLMClient(model_id=model_id)
                response = self.bedrock_clients[model_id].call_llm(
                    cacheable_parts, options
                )
                
                # Track timing
                llm_duration = time.time() - llm_start
                self.total_llm_time += llm_duration
                self.llm_call_times.append(llm_duration)

                # Track tokens from Bedrock response
                self._track_tokens(response)

                return response
            except Exception as e:
                # In both production and development, Bedrock failure is a hard error
                LOG.error("Bedrock call failed: %s", e)
                raise
        else:
            # Fallback to Anthropic (only when Bedrock is explicitly disabled and in development mode)
            if not self.is_production and ANTHROPIC_API_KEY:
                try:
                    if model_id not in self.anthropic_clients:
                        self.anthropic_clients[model_id] = LLMClient(model_id=model_id)
                    full_prompt = "".join(cacheable_parts)
                    response = self.anthropic_clients[model_id].call_llm(
                        full_prompt, options
                    )
                    
                    # Track timing
                    llm_duration = time.time() - llm_start
                    self.total_llm_time += llm_duration
                    self.llm_call_times.append(llm_duration)

                    # Track tokens from Anthropic response
                    self._track_tokens(response)

                    return response
                except Exception as e:
                    # Log Anthropic errors but don't send to Sentry
                    LOG.error("Anthropic call failed: %s", e)

            # In development mode: both Bedrock disabled and Anthropic unavailable
            LOG.error("No LLM provider available in development mode")

    def get_token_stats(self) -> dict:
        """Get comprehensive token usage statistics."""
        elapsed = time.time() - self.start_time
        elapsed_mins = elapsed / 60
        return {
            "total_calls": self.total_calls,
            "total_input_tokens": self.total_input_tokens,
            "total_output_tokens": self.total_output_tokens,
            "total_tokens": self.total_input_tokens + self.total_output_tokens,
            "cache_read_tokens": self.total_cache_read_tokens,
            "cache_write_tokens": self.total_cache_write_tokens,
            "elapsed_seconds": elapsed,
            "elapsed_minutes": elapsed_mins,
            "tokens_per_minute": (
                (self.total_input_tokens + self.total_output_tokens) / elapsed_mins
                if elapsed_mins > 0
                else 0
            ),
            "avg_input_per_call": (
                self.total_input_tokens / self.total_calls
                if self.total_calls > 0
                else 0
            ),
            "avg_output_per_call": (
                self.total_output_tokens / self.total_calls
                if self.total_calls > 0
                else 0
            ),
        }


llm_client = UnifiedLLMClient()
