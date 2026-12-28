from common.common import ask

question = "What is internet?"

roles = {
    "No role": None,
    "Storyteller": "You are a story teller for childeren under 5. Use a tiny story of 3 sentences.",
    "Engineer": "You are a Network engineer.  Answer in exactly 2 technical sentences.",
}

for name, role in roles.items():
    answer = ask(question, system=role)
    print(f"Role: {name}\n")
    print(f"Answer: {ask(question, system=role, max_tokens=300).output_text}\n")