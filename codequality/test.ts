import { llmClient } from './llm';

async function testLLMClient() {
  console.log('Testing LLM client with bearer token authentication...');
  
  // Check environment variables
  if (!process.env.AWS_BEARER_TOKEN_BEDROCK) {
    console.error('ERROR: AWS_BEARER_TOKEN_BEDROCK environment variable not set');
    console.log('Please set:');
    console.log('export AWS_BEARER_TOKEN_BEDROCK=your_bedrock_api_key');
    console.log('export AWS_REGION=us-east-1  # or your preferred region');
    return;
  }
  
  const region = process.env.AWS_REGION || 'us-east-1';
  console.log(`Using region: ${region}`);
  
  try {
    const testPrompt = `
Please analyze this simple TypeScript code and return a JSON array of findings:

\`\`\`typescript
function add(a, b) {
  return a + b;
}
\`\`\`

Return findings in this format:
[
  {
    "line": 1,
    "rule": "no-implicit-any",
    "msg": "Parameters should have explicit types"
  }
]
`;

    console.log('Sending test request to Claude...');
    const response = await llmClient.callLLM(testPrompt, {
      maxTokens: 512,
      temperature: 0.1
    });
    
    console.log('Response received!');
    console.log('Content:', response.content);
    
    if (response.usage) {
      console.log('Token usage:', response.usage);
    }
    
    // Try to parse as JSON to verify format
    try {
      const findings = JSON.parse(response.content);
      console.log('Successfully parsed as JSON:', findings);
    } catch (e) {
      console.log('Note: Response is not valid JSON, but that\'s okay for this test');
    }
    
  } catch (error) {
    console.error('Test failed:', error);
    
    if (error instanceof Error) {
      if (error.message.includes('ExpiredToken')) {
        console.log('\nYour API key has expired. Please generate a new one from the Bedrock console.');
      } else if (error.message.includes('AccessDenied')) {
        console.log('\nAccess denied. Please check:');
        console.log('1. Your API key is valid');
        console.log('2. The region is correct');
        console.log('3. Claude 3.7 Sonnet is available in your region');
      }
    }
  }
}

// Run the test
testLLMClient().catch(console.error); 