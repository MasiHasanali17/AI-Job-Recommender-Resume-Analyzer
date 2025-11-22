import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

response = genai.chat.create(
    model="gemini-1.5",
    messages=[{"role": "user", "content": "Say hello"}]
)

print(response.last)
