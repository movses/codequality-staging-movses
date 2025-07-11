import {
  BedrockRuntimeClient,
  ConverseCommand,
  Message,
} from "@aws-sdk/client-bedrock-runtime";

export interface LLMCallOptions {
  maxTokens?: number;
  temperature?: number;
  topP?: number;
}

export interface LLMResponse {
  content: string;
  usage?: {
    inputTokens: number;
    outputTokens: number;
  };
}

export class LLMClient {
  private client: BedrockRuntimeClient;
  private modelId: string;

  constructor(modelId: string = "anthropic.claude-sonnet-4-20250514-v1:0") {
    // Client auto-discovers region and token from environment variables
    // AWS_REGION and AWS_BEARER_TOKEN_BEDROCK
    this.client = new BedrockRuntimeClient({});
    this.modelId = modelId;
  }

  async callLLM(prompt: string, options: LLMCallOptions = {}): Promise<LLMResponse> {
    const userMessage: Message = {
      role: "user",
      content: [{ text: prompt }],
    };

    const command = new ConverseCommand({
      modelId: this.modelId,
      messages: [userMessage],
      inferenceConfig: {
        maxTokens: options.maxTokens || 4096,
        temperature: options.temperature || 0.1,
        topP: options.topP || 0.9,
      },
    });

    try {
      const response = await this.client.send(command);
      
      const content = response.output?.message?.content?.[0]?.text || "";
      
      return {
        content,
        usage: response.usage ? {
          inputTokens: response.usage.inputTokens || 0,
          outputTokens: response.usage.outputTokens || 0,
        } : undefined,
      };
    } catch (error) {
      console.error("LLM call failed:", error);
      throw new Error(`LLM call failed: ${error instanceof Error ? error.message : String(error)}`);
    }
  }
}

// Export a default instance for convenience
export const llmClient = new LLMClient(); 