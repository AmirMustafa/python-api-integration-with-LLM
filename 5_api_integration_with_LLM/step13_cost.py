from common.pricing import PRICES, cost

# A support bot: 10,000 questions a day, 500 tokens in and 200 tokens out each
for model in PRICES:
    per_day = 10_000 * cost(model, 500, 200)
    print(f"{model}: ${per_day:.2f} per day")