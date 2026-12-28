import time
from common.common import ask

puzzle = "A bat and a ball cost ₹110 in total. The bat costs ₹100 more than the ball. What does the ball cost?"

for level in ["minimal", "high"]:
    start = time.time()
    r = ask(puzzle, thinking=level, max_tokens=4000)
    seconds = time.time() - start
    print(f"--- thinking: {level} ---")
    print(r.output_text)
    print(f"[{seconds:.1f} seconds | thinking tokens: {r.usage.total_thought_tokens or 0} | answer tokens: {r.usage.total_output_tokens}]\n")