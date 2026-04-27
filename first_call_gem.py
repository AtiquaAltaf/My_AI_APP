import os
from google.genai import types
from google import genai
from dotenv import load_dotenv

# .env file se keys load karein
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

try:
    response = client.models.generate_content (
        model="gemini-2.0-flash", 
        config=types.GenerateContentConfig(
            system_instruction="You are a helpful AI assistant for python learners.",
            temperature=0.7,
            max_output_tokens=500,
        ),
        contents='Explain what a Python list is in 2 sentences.'
    )

    answer = response.text
    print('RESPONSE:', answer)
    print('Tokens used - Prompt:', response.usage_metadata.prompt_token_count)
    print('Tokens used - Response:', response.usage_metadata.candidates_token_count) 
    print('Tokens used - Total:', response.usage_metadata.total_token_count)

except Exception as e:
    print(f"Error: {e}")