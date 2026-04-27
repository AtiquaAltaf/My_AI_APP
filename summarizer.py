#summarizer.py
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

def summarize_text(
    text: str,
    style: str = 'bullet',    # 'bullet' | 'paragraph' | 'tldr'
    max_bullets: int = 5,
    language: str = 'English'
) -> dict:
    """
    Summarize any text using gemini-2.5-flash.
    Returns the summary and usage metadata.
    """
    if style == 'bullet':
        format_instruction = f'in exactly {max_bullets} bullet points'
    elif style == 'paragraph':
        format_instruction = 'in one clear paragraph of 3-4 sentences'
    else:  # tldr
        format_instruction = 'as a single sentence TLDR (Too Long Didn\'t Read)'

    prompt = f"""Summarize the following text {format_instruction}.
Output in {language}.
Focus on the most important facts and key insights.
Do not include your own opinions.

TEXT TO SUMMARIZE:
{text}"""

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        config=types.GenerateContentConfig(
            system_instruction='You are an expert summarizer. Be concise and accurate.',
            temperature=0,              # 0 = deterministic, consistent summaries
            max_output_tokens=600,      # ← not max_tokens
        ),
        contents=prompt
    )

    return {
        'summary': response.text,                                           # ← not response.choices[0]...
        'input_tokens': response.usage_metadata.prompt_token_count,        # ← not response.usage...
        'output_tokens': response.usage_metadata.candidates_token_count,   # ← not response.usage...
        'model': 'gemini-2.5-flash'
    }

# --- TEST ---
sample = """
Artificial intelligence is transforming industries worldwide. In healthcare,
AI algorithms can detect diseases from medical scans faster than human doctors.
In finance, AI systems process millions of transactions per second to detect
fraud. In education, personalized AI tutors adapt to each student's learning
pace. Pakistan's IT sector is also embracing AI, with startups like Systems
Limited and Arbisoft investing heavily in AI-powered solutions. However,
experts warn about job displacement and the need for reskilling the workforce.
"""

result = summarize_text(sample, style='bullet', max_bullets=3)
print(result['summary'])
print(f"\nCost: ~${result['input_tokens'] * 0.00000015:.6f}")