PRICES = {   # model: (input price, output price) in $ per 1 million tokens
    "gemini-3.5-flash-lite": (0.30, 2.50),
    "gemini-3.8-flash":      (1.50, 7.50),    # price from 1 Jan 2027 (0.75 / 3.75 before that)
    "gemini-4-carbon":       (4.00, 20.00),
}

def cost(model, input_tokens, output_tokens):
    """Cost of one call in dollars."""
    price_input, price_output = PRICES[model]
    return (input_tokens * price_input + output_tokens * price_output) / 1_000_000