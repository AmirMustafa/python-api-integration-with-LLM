from common.common import count

long_prompt = """You are a smart AI assistant working in a customer support environment. Your task is to read the following user message carefully and decide whether their tone is Positive, Neutral, or Very Negative. Please respond with only one of the three options: Positive, Neutral, or Very Negative.
Message: "I've been waiting for an order update for 5 days now. This is frustrating." """

short_prompt = short_prompt = """Classify the sentiment as: Positive, Neutral, or Very Negative.
Message: "I've been waiting for an order update for 5 days now. This is frustrating." """

for text in  ["AI", "Unbelievable", "Explain artificial intelligence in simple words.", "नमस्ते, आप कैसे हैं?"]:
    print(f"{text}: {count(text)} tokens")
    print()
print(f"Long prompt: {count(long_prompt)} tokens")
print(f"Short prompt: {count(short_prompt)} tokens")