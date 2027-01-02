import asyncio
import time
from common.common import client, MODEL

reviews = ["Loved it! Fast delivery.", "The box was damaged and nobody replies.", "It's okay. Does the job."]

async def classify(review):
    r = await client.aio.interactions.create(
        model=MODEL,
        input= f"Classify the sentiment as Positive, Negative or Neutral: {review}",
        generation_config={
            "max_output_tokens": 100,
            "thinking_level": "minimal",
        },
    )
    return r.output_text.strip()

async def main():
    start = time.time()
    results = await asyncio.gather(*[classify(review) for review in reviews])
    
    # asyncio.gather  - Run multiple tasks concurrently and collect the results
    
    #Zip - Combine two lists into a single list of tuples
    for review, result in zip(reviews, results):
        print(f"{result:10} {review}")
    print(f"Time taken: {time.time() - start:.2f} seconds")
    
asyncio.run(main())


# EG:
# names = ["Amir", "Ali", "John"]
# ages = [34, 25, 30]
# cities = ["Bangalore", "Delhi", "Mumbai"]

# result = list(zip(names, ages, cities))

# print(result)


# O/P:
    
#     [
#     ('Amir', 34, 'Bangalore'),
#     ('Ali', 25, 'Delhi'),
#     ('John', 30, 'Mumbai')
# ]