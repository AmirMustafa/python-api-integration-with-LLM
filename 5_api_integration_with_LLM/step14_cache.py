import time
from common.common import ask

cache = {}
def ask_cached(prompt, **settings):
    key = (prompt.strip().lower(), str(settings))
    if key in cache:
        return cache[key], "cache"
    text = ask(prompt, **settings).output_text
    cache[key] = text
    return text, "LLM"

for q in ["What is the capital of France?", "What is the capital of France?", "what is the capital of france? "]:
    start = time.time()
    answer, source = ask_cached(q, max_tokens=50)
    print(f"Reading from {source} in {time.time() - start:.2f} seconds: {answer}")
    print()
    