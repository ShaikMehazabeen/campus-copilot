import os                      # lets Python read environment settings
from dotenv import load_dotenv # the helper we just installed

load_dotenv()                  # reads the .env file

key = os.getenv("GEMINI_API_KEY")  # looks up the value by name

if key:
    # Show only the first 4 characters, never the whole key
    print("Key found! Starts with:", key[:4])
else:
    print("Key NOT found. Check your .env file.")