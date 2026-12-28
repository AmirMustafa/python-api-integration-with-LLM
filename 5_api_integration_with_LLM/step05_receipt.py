from common.common import client, MODEL

response = client.interactions.create(
    model=MODEL,
    input="Explain AI in simple words."
)

print(response.output_text)

print("\n Status:", response.status)
print("\n Input tokens:", response.usage.total_input_tokens)
print("\n Output tokens:", response.usage.total_output_tokens)