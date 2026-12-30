from google import genai
from common.common import MODEL
from common.reliability import explain_error

bad_client = genai.Client(api_key="bad_api_key")

try:
    bad_client.interactions.create(model=MODEL, input="What is the capital of France?")
except Exception as e:
    code, message = explain_error(e)
    print(f"Error code: {code}")
    print(f"Error message: {message}")