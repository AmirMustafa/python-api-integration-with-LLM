from common.common import ask, count

sentence = "Unbelievable! Tokenization is fun, isn't it?"

r = ask(f"Act like a tokenizer. Split this sentence into tokens (words, word parts, punctuation). "
        f"Reply with the tokens separated by ' | ' and nothing else.\nSentence: {sentence}")

guess = [t for t in r.output_text.split(' | ') if t.strip()]

print(r.output_text)
print("LLM's guess:", len(guess), "tokens")
print("Real count: ", count(sentence), "tokens")