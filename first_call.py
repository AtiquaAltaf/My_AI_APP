 # client daga to ya karna ha ya as a template ha
import os
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()
client = OpenAI(ai_key=os.getenv("OPENAI_API_KEY"))
response = client.chat.completions.create(
    model="gpt-4o-mini",
    temperature=0.7,
    max_tokens=500,
    messages=[

        {'role': 'system', 
         'content': 'You are a helpful AI assistant for python learners.'}, #system prompt

         {'role' : 'user',
          'content' : 'Explain what a python list is in 2 sentences.'}  #user prompt
    ]
)
answer = response.choices[0].message.content     #list ha jisma chatgpt ka multiple responses atta han
print('RESPONSE:', answer)

print('Tokens used - Prompt:', response.usage.prompt_tokens)
print('Tokens used - Response:', response.usage.completion_tokens )
print('Tokens used - Total:', response.usage.total_tokens)