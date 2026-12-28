from common.common import client, MODEL
from common.system_instructions import SPACEBOT

last_id = None

while True:
    question = input("You: ").strip()
    if question.lower() in ["quit", "exit", "bye", "goodbye", ""]:
        print("SpaceBot: Bye! Keep looking up. 🚀")
        break

    request = {
        "model": MODEL,
        "input": question,
        "system_instruction": SPACEBOT,
    }
    if last_id:
        request["previous_interaction_id"] = last_id

    reply = client.interactions.create(**request)
    last_id = reply.id
    print("SpaceBot:", reply.output_text, "\n")