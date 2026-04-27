# File: cost_estimator_gemini.py
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

def count_tokens(text: str, model: str = 'gemini-2.5-flash') -> int:
    """Count tokens using Gemini's own token counter (no tiktoken needed)."""
    result = client.models.count_tokens(
        model=model,
        contents=text
    )
    return result.total_tokens

def estimate_cost(prompt: str, response_tokens: int = 500,
                  model: str = 'gemini-2.5-flash') -> dict:
    """Estimate the cost of one API call."""

    # Current Gemini pricing per 1K tokens (verify at ai.google.dev/pricing)
    # Prompts <= 200K tokens use these rates
    PRICING = {
        'gemini-2.5-flash': {'input': 0.00015,  'output': 0.00060},
        'gemini-2.5-pro':   {'input': 0.00125,  'output': 0.01000},
        'gemini-2.0-flash': {'input': 0.000075, 'output': 0.00030},
    }

    prompt_tokens = count_tokens(prompt, model)
    prices = PRICING.get(model, PRICING['gemini-2.5-flash'])

    input_cost  = (prompt_tokens / 1000)  * prices['input']
    output_cost = (response_tokens / 1000) * prices['output']
    total_cost  = input_cost + output_cost

    return {
        'model'                       : model,
        'prompt_tokens'               : prompt_tokens,
        'estimated_response_tokens'   : response_tokens,
        'input_cost_usd'              : round(input_cost, 6),
        'output_cost_usd'             : round(output_cost, 6),
        'total_cost_usd'              : round(total_cost, 6),
        'cost_for_1000_calls_usd'     : round(total_cost * 1000, 2)
    }

# --- Test it ---
sample_prompt = "Summarize this article in 3 bullet points: " + ("text " * 200)
result = estimate_cost(sample_prompt)
for k, v in result.items():
    print(f'{k:35s}: {v}')