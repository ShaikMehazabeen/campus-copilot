import os
import sys

from dotenv import load_dotenv   # reads the .env file
from google import genai         # the Gemini library

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    sys.exit("GEMINI_API_KEY not found. Check your .env file.")

# The client is our connection to Gemini
client = genai.Client(api_key=api_key)

try:
    # Send one question and get one answer back
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="In one sentence, explain what an AI agent is to a college student.",
    )
    print(response.text)
except Exception as e:
    print(f"Gemini call failed: {e}")