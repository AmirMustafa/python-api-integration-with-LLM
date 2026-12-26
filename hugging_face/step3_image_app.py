import gradio as gr
from transformers import pipeline

image_classifier = pipeline("image-classification", model="google/vit-base-patch16-224")

def what_is_it(image):
    results = image_classifier(image)
    return {r["label"]:r["score"] for r in results}

demo = gr.Interface(
    fn = what_is_it,
    inputs = gr.Image(type="pil", label="Upload a photo"),
    outputs = gr.Label(num_top_classes=3, label="My best guesses"),
    title="What is it?",
)

if __name__ == "__main__":
    demo.launch()