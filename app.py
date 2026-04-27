from dotenv import load_dotenv
import os
load_dotenv()

OPENAI_KEY = os.getenv("OPENAI_API_KEY")
GEMINI_KEY = os.getenv("GEMINI_API_KEY")

if not OPENAI_KEY:
    raise ValueError("OPENAI_API_KEY not found. Did you create your .env file?")

print('Key loaded successfully. Length:', len(OPENAI_KEY))


from dotenv import load_dotenv
import os
load_dotenv()

OPENAI_KEY = os.getenv("OPENAI_API_KEY")
GEMINI_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_KEY:
    raise ValueError("GEMINI_API_KEY not found. Did you create your .env file?")

print('Key loaded successfully. Length:', len(GEMINI_KEY))