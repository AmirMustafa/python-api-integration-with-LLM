from common.common import ask

cut = ask("Write a story about a robot who learns to cook.", max_tokens=40)
print(f"LIMIT ONLY | status: {cut.status}")
print(cut.output_text)

print()

short = ask("Write a story about a robot who learns to cook. Use exactly 2 short sentences.", max_tokens=200)
print(f"ASK + LIMIT | status: {short.status}")
print(short.output_text)