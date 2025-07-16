import json
import os

from .llm import llm_client
from .code_types import LLMCallOptions


def test_llm_client():
    """Test the LLM client with Anthropic API authentication."""
    print('Testing LLM client with Anthropic API authentication...')
    
    # Check environment variables
    if not os.environ.get('ANTHROPIC_API_KEY'):
        print('ERROR: ANTHROPIC_API_KEY environment variable not set')
        print('Please set:')
        print('export ANTHROPIC_API_KEY=your_anthropic_api_key')
        return
    
    print('Using Anthropic API directly')
    
    try:
        test_prompt = """
            Please analyze this simple TypeScript code and return a JSON array of findings:

            ```typescript
            function add(a, b) {
            return a + b;
            }
            ```

            Return findings in this format:
            [
            {
                "line": 1,
                "rule": "no-implicit-any",
                "msg": "Parameters should have explicit types"
            }
            ]
            """

        print('Sending test request to Claude...')
        response = llm_client.call_llm(test_prompt, LLMCallOptions(
            max_tokens=2048,
            temperature=0.1
        ))
        
        print('Response received!')
        print('Content:', response.content)
        
        if response.usage:
            print('Token usage:', response.usage)
        
        # Try to parse as JSON to verify format
        try:
            findings = json.loads(response.content)
            print('Successfully parsed as JSON:', findings)
        except json.JSONDecodeError:
            print('Note: Response is not valid JSON, but that\'s okay for this test')
        
    except Exception as error:
        print(f'Test failed: {error}')
        
        error_str = str(error)
        if 'authentication_error' in error_str.lower():
            print('\nAuthentication error. Please check:')
            print('1. Your ANTHROPIC_API_KEY is valid')
            print('2. The API key has sufficient permissions')
        elif 'permission_error' in error_str.lower():
            print('\nPermission error. Please check:')
            print('1. Your API key is valid')
            print('2. Your account has access to the specified model')


def main():
    """Run the test."""
    test_llm_client()


if __name__ == '__main__':
    main() 