from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-xlm-roberta-base-sentiment",
)

sentences = [
    "I love this class!",
    "यह फिल्म बहुत अच्छी थी।",       # Hindi: "This movie was very good."
    "बस फिर से देर से आई।",          # Hindi: "The bus came late again."
]

for s in sentences:
    print(s, "->", classifier(s))