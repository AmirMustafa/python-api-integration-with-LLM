# 1. Import tools
import os
from dotenv import load_dotenv
from google import genai

# 2. Read your key from .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY", "").strip()

if not api_key:
    raise SystemExit("Gemini API key not found. Check your .env file")

# 3. connect
client = genai.Client(api_key=api_key)

# 4. Choose a model
MODEL = "gemini-3.5-flash-lite"

# 5. Send the prompt
response = client.interactions.create(
    model = MODEL,
    input = "Explain AI in simple words"
)

# 6. Print the answer
print(response)
