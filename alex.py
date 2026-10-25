import json
import os
import requests

URL = "http://127.0.0.1:8080/v1/chat/completions"
HISTORY_FILE = "data/history.json"
MAX_MESSAGES = 40


IDENTITY_FILE = "identity.md"


def load_identity():
    with open(IDENTITY_FILE, "r", encoding="utf-8") as f:
        return f.read()


IDENTITY = load_identity()

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_history():
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2, ensure_ascii=False)


history = load_history()



def think(message):
    history.append({"role": "user", "content": message})
    letter = {"messages": [{"role": "system", "content": IDENTITY}] + history[-MAX_MESSAGES:]}

    try:
        response = requests.post(URL, json=letter, timeout=120)
        data = response.json()
        reply = data["choices"][0]["message"]["content"]
    except requests.exceptions.RequestException:
        history.pop()
        return "My brain isn't responding. Is the server running?"

    history.append({"role": "assistant", "content": reply})
    save_history()
    return reply
   

print("ALEX is online. Type 'bye' to quit.")
while True:
    message =  input("You: ")
    if message.lower().strip("? ! . ,")== "bye":
        break
    reply = think(message)
    print("ALEX: ", reply)

print("ALEX: Later!.")