import re

def parse_message(text):
    temp = re.search(r"Temp:\s*(\d+)", text)
    light = re.search(r"Light:\s*(\w+)", text)
    noise = re.search(r"Noise:\s*(\w+)", text)

    return {
        "temperature": int(temp.group(1)) if temp else None,
        "light": light.group(1).lower() if light else "unknown",
        "noise": noise.group(1).lower() if noise else "unknown"
    }