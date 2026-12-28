import os
from dotenv import load_dotenv
from google import genai

# Read the key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY", "").strip()

if not api_key:
    raise SystemExit("GEMINI_API_KEY not found. Check your .env file.")

client = genai.Client(api_key=api_key) # connection to the API
MODEL = "gemini-3.5-flash-lite"

def ask(prompt, system=None, max_tokens=500, thinking="minimal", model=MODEL):
    """Send a prompt to the model and return the response."""
    request = {
        "model": model,
        "input": prompt,
        "generation_config": {
            "max_output_tokens": max_tokens,
            "thinking_level": thinking,
        },
    }
    if system:
        request["system_instruction"] = system
    return client.interactions.create(**request)

def count(text):
    """Number of tokens in the text."""
    return client.models.count_tokens(model=MODEL, contents=text).total_tokens