import os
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
            api_key = os.getenv('ANTHROPIC_API_KEY')
            print(f"Anthropic API key: {api_key}")
            if not api_key:
                raise ValueError("ANTHROPIC_API_KEY environment variable is required")
            self._client = anthropic.Anthropic(api_key=api_key)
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
        """Check if the current model supports prompt caching."""
        supported_models = ["claude-3-7-sonnet", "claude-4-0-sonnet"]
        return self.model_key in supported_models

    def call_llm(
        self,
        prompt: str,
        options: Optional[LLMCallOptions] = None,
        cacheable_part: Optional[str] = None,
    ) -> LLMResponse:
        if options is None:
            options = LLMCallOptions()

        try:
            # Build conversation with optional prompt caching
            if cacheable_part and self._supports_prompt_caching():
                content = [
                    {"text": cacheable_part},
                    {"cachePoint": {"type": "default"}},
                    {"text": prompt},
                ]
            else:
                # Fallback: single content block
                full_prompt = (cacheable_part or "") + prompt
                content = [{"text": full_prompt}]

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
                } 

            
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
        prompt: str,
        options: Optional[LLMCallOptions] = None,
        complexity: str = "simple",
        cacheable_part: Optional[str] = None,
    ) -> LLMResponse:
        model_id = self._get_model_for_complexity(complexity)
        if self.use_bedrock:
            try:
                if model_id not in self.bedrock_clients:
                    self.bedrock_clients[model_id] = BedrockLLMClient(model_id=model_id)
                return self.bedrock_clients[model_id].call_llm(
                    prompt, options, cacheable_part
                )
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
        # Anthropic client doesn't support caching, so combine prompts
        full_prompt = (cacheable_part or "") + prompt
        return self.anthropic_clients[model_id].call_llm(full_prompt, options)


llm_client = UnifiedLLMClient()
