# File: resume_analyzer.py
import os
import json
import time
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

def analyze_resume(resume_text: str, target_role: str = 'AI/ML Engineer') -> dict:
    """
    Analyze a resume and return structured JSON feedback.
    Returns dict with scores (0-10) and actionable recommendations.
    """

    prompt = f"""Analyze this resume for a {target_role} position.
Return ONLY valid JSON. No explanation. No markdown. Just the JSON object.

Required JSON structure:
{{
  "overall_score": <int 0-10>,
  "summary": "<2 sentence overall assessment>",
  "scores": {{
    "technical_skills": <int 0-10>,
    "experience": <int 0-10>,
    "education": <int 0-10>,
    "presentation": <int 0-10>,
    "ats_compatibility": <int 0-10>
  }},
  "strengths": ["<strength 1>", "<strength 2>", "<strength 3>"],
  "weaknesses": ["<weakness 1>", "<weakness 2>"],
  "missing_skills": ["<skill 1>", "<skill 2>", "<skill 3>"],
  "top_recommendation": "<single most impactful improvement>"
}}

RESUME:
{resume_text}
"""

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                config=types.GenerateContentConfig(
                    system_instruction=('You are an expert HR consultant and resume reviewer. '
                                        'Always respond with valid JSON only. No extra text.'),
                    temperature=0,
                    max_output_tokens=2000,     # ← increased for thinking model
                ),
                contents=prompt
            )

            raw_output = response.text.strip()

            # Step 1: Remove markdown fences if present
            if '```' in raw_output:
                raw_output = raw_output.split('```')[1]
                if raw_output.startswith('json'):
                    raw_output = raw_output[4:]
                raw_output = raw_output.strip()

            # Step 2: Extract just the JSON object (ignore any text before/after)
            start = raw_output.find('{')
            end   = raw_output.rfind('}') + 1
            if start != -1 and end != 0:
                raw_output = raw_output[start:end]

            try:
                return json.loads(raw_output)
            except json.JSONDecodeError as e:
                return {'error': f'JSON parsing failed: {str(e)}', 'raw': raw_output}

        except Exception as e:
            if '503' in str(e) and attempt < 2:
                print(f"Server busy, retrying in 10 seconds... (attempt {attempt+1}/3)")
                time.sleep(10)
            else:
                raise

# --- TEST ---
sample_resume = """
John Ahmed | Lahore, Pakistan | john@email.com
B.Sc Computer Science, FAST NUCES 2022
Skills: Python, TensorFlow, basic SQL, some NLP
Experience: 1 year internship at local software house (web scraping)
Projects: Image classifier (MNIST), Chatbot using NLTK
"""

result = analyze_resume(sample_resume)
print(json.dumps(result, indent=2))