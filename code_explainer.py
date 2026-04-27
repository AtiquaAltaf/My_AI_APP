# File: code_explainer.py
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
import time

load_dotenv()
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

def explain_code(
    code: str,
    audience: str = 'beginner',   # beginner | intermediate | expert
    language: str = 'auto-detect',
    include_improvements: bool = True
) -> str:
    """Explain a code snippet in plain language for the target audience."""

    audience_map = {
        'beginner':     'a complete beginner with no programming background',
        'intermediate': 'a developer with 1-2 years of Python experience',
        'expert':       'an experienced senior developer'
    }

    improvements_section = """
## Potential Improvements
List 2-3 specific improvements with brief code snippets if helpful.""" if include_improvements else ''

    prompt = f"""You are a coding instructor. Explain the following code to {audience_map.get(audience, audience_map['beginner'])}.

Structure your response EXACTLY like this:
## What This Code Does
One sentence overview.

## Line-by-Line Breakdown
Go through each important line or block. Use simple language.

## Key Concepts Used
List the programming concepts this code uses.{improvements_section}

CODE TO EXPLAIN:
```{language}
{code}
```
"""

    for attempt in range(3):                         # auto-retry on 503
        try:
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                config=types.GenerateContentConfig(
                    system_instruction='You are a patient, clear coding instructor who never condescends.',
                    temperature=0.2,                 # low = accurate explanations
                    max_output_tokens=2000,
                ),
                contents=prompt
            )
            return response.text

        except Exception as e:
            if '503' in str(e) and attempt < 2:
                print(f"Server busy, retrying in 10 seconds... (attempt {attempt+1}/3)")
                time.sleep(10)
            else:
                raise

# --- TEST ---
test_code = """
def fibonacci(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci(n-1, memo) + fibonacci(n-2, memo)
    return memo[n]
"""

print(explain_code(test_code, audience='beginner'))