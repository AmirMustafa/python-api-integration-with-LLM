from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

sentences = [
    "The food at this restaurant was amazing.",
    "The bus was late again.",
    "Great, my phone died again.",
]

for s in sentences:
    print(s, " -> ", classifier(s))