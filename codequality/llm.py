"""
LLM client for Anthropic API (formerly AWS Bedrock).
"""

import json
import os
from typing import Optional

# import boto3
# from botocore.exceptions import ClientError

import anthropic

from .code_types import LLMCallOptions, LLMResponse


class LLMClient:
    """Client for calling LLM models via Anthropic API."""
    
    def __init__(self, model_id: str = "claude-3-5-sonnet-20241022"):
        """Initialize the LLM client.
        
        Args:
            model_id: The Anthropic model ID to use
        """
        # Lazy initialization - create client only when needed
        self._client = None
        self.model_id = model_id
    
    @property
    def client(self):
        """Get the Anthropic client, creating it if needed."""
        if self._client is None:
            # Client auto-discovers API key from ANTHROPIC_API_KEY environment variable
            self._client = anthropic.Anthropic()
        return self._client
    
    def call_llm(self, prompt: str, options: Optional[LLMCallOptions] = None) -> LLMResponse:
        """Call the LLM with a prompt.
        
        Args:
            prompt: The prompt to send to the LLM
            options: Optional configuration for the LLM call
            
        Returns:
            LLMResponse with content and usage information
            
        Raises:
            Exception: If the LLM call fails
        """
        if options is None:
            options = LLMCallOptions()
        
        try:
            response = self.client.messages.create(
                model=self.model_id,
                max_tokens=options.max_tokens,
                temperature=options.temperature,
                top_p=options.top_p,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            
            # Extract content from response
            content = ""
            if response.content and len(response.content) > 0:
                content = response.content[0].text
            
            # Extract usage information
            usage = None
            if response.usage:
                usage = {
                    'inputTokens': response.usage.input_tokens,
                    'outputTokens': response.usage.output_tokens,
                }
            
            return LLMResponse(content=content, usage=usage)
            
        except anthropic.APIError as error:
            print(f"Anthropic API call failed: {error}")
            raise Exception(f"Anthropic API call failed: {error}")
        except Exception as error:
            print(f"LLM call failed: {error}")
            raise Exception(f"LLM call failed: {error}")


# Commented out AWS Bedrock implementation
"""
# AWS Bedrock implementation (commented out)
class LLMClient:
    def __init__(self, model_id: str = "anthropic.claude-sonnet-4-20250514-v1:0"):
        self._client = None
        self.model_id = model_id
    
    @property
    def client(self):
        if self._client is None:
            self._client = boto3.client('bedrock-runtime')
        return self._client
    
    async def call_llm(self, prompt: str, options: Optional[LLMCallOptions] = None) -> LLMResponse:
        if options is None:
            options = LLMCallOptions()
        
        user_message = {
            "role": "user",
            "content": [{"text": prompt}]
        }
        
        try:
            response = self.client.converse(
                modelId=self.model_id,
                messages=[user_message],
                inferenceConfig={
                    "maxTokens": options.max_tokens,
                    "temperature": options.temperature,
                    "topP": options.top_p,
                }
            )
            
            content = ""
            if response.get('output', {}).get('message', {}).get('content'):
                content = response['output']['message']['content'][0].get('text', '')
            
            usage = None
            if response.get('usage'):
                usage = {
                    'inputTokens': response['usage'].get('inputTokens', 0),
                    'outputTokens': response['usage'].get('outputTokens', 0),
                }
            
            return LLMResponse(content=content, usage=usage)
            
        except ClientError as error:
            print(f"LLM call failed: {error}")
            raise Exception(f"LLM call failed: {error}")
        except Exception as error:
            print(f"LLM call failed: {error}")
            raise Exception(f"LLM call failed: {error}")
"""

# Export a default instance for convenience
llm_client = LLMClient() 