import json

def get_latest_message():
    with open("export.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    messages = data["messages"]

    for msg in reversed(messages):
        if isinstance(msg.get("text"), str):
            return msg

    return None