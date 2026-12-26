import gradio as gr
from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

def check_mood(text):
    result = classifier(text)[0]        # e.g. {'label': 'POSITIVE', 'score': 0.99}
    return {result["label"]:result["score"]}

demo = gr.Interface(
    fn=check_mood,
    inputs=gr.Textbox(label="Type a sentence"),
    outputs=gr.Label(label="Mood"),
    title="Mood Checker",
    examples=["I love this class", "The bus was late again"]
)

if __name__ == "__main__":
    demo.launch()