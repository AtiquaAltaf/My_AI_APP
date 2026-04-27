# File: email_generator.py
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()                                              # ← was missing
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

def generate_email(
    bullet_points: str,
    tone: str = 'professional',
    recipient_type: str = 'client',
    sender_name: str = 'Asad',
    include_subject: bool = True
) -> str:

    tone_guide = {
        'professional': 'clear, respectful, and business-appropriate',
        'friendly':     'warm, approachable, and conversational but still professional',
        'formal':       'highly formal, no contractions, traditional business language',
        'urgent':       'polite but time-sensitive, makes the urgency clear without being rude'
    }

    subject_instruction = (
        'Start with "Subject: [subject line]" on the first line, then a blank line, then the email body.'
        if include_subject else 'Do not include a subject line. Start directly with the salutation.'
    )

    prompt = f"""Write a {tone_guide.get(tone, 'professional')} email to a {recipient_type}.
{subject_instruction}
Sign the email from {sender_name}.

KEY POINTS TO INCLUDE:
{bullet_points}

Write only the email. No explanations. No notes. Just the email."""

    response = client.models.generate_content(       # ← fixed
        model='gemini-2.5-flash',                    # ← fixed
        config=types.GenerateContentConfig(
            system_instruction=('You are a professional business communication expert. '
                                'Write clear, effective emails that achieve their goal.'),
            temperature=0.4,
            max_output_tokens=1000,                   # ← fixed
        ),
        contents=prompt                              # ← fixed
    )
    return response.text                             # ← fixed

# --- TEST ---
bullet_points = """
- Following up on project proposal sent last week
- Need a decision by Friday because we have another client offer
- Happy to schedule a 15-minute call to answer any questions
- Project cost is $500, delivery in 2 weeks
"""

email = generate_email(bullet_points, tone='professional', recipient_type='potential client')
print(email)