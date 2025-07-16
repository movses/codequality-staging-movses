import json
import os
from typing import Optional

import anthropic

from .code_types import LLMCallOptions, LLMResponse


class LLMClient:
    """Client for calling LLM models via Anthropic API."""
    
    def __init__(self, model_id: str = "claude-3-5-sonnet-20241022"):
        """Initialize the LLM client."""
        self._client = None
        self.model_id = model_id
    
    @property
    def client(self):
        """Get the Anthropic client, creating it if needed."""
        if self._client is None:
            self._client = anthropic.Anthropic()
        return self._client
    
    def call_llm(self, prompt: str, options: Optional[LLMCallOptions] = None) -> LLMResponse:
        """Call the LLM with a prompt."""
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
            
            content = ""
            if response.content and len(response.content) > 0:
                content_block = response.content[0]
                content = getattr(content_block, 'text', '')
            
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


llm_client = LLMClient() 