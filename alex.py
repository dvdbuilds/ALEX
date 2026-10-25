import json
import os
import requests
from tools.registry import TOOLS, run_tool
from safety import is_allowed

URL = "http://127.0.0.1:8080/v1/chat/completions"
HISTORY_FILE = "data/history.json"
MAX_MESSAGES = 40
MAX_TOOL_ROUNDS = 5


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



def ask_brain():
    letter = {
        "messages": [{"role": "system", "content": IDENTITY}] + history[-MAX_MESSAGES:],
        "tools": TOOLS,
    }
    response = requests.post(URL, json=letter, timeout=120)
    return response.json()["choices"][0]["message"]


def think(message):
    start = len(history)
    history.append({"role": "user", "content": message})

    try:
        for attempt in range(MAX_TOOL_ROUNDS):
            answer = ask_brain()

            if answer.get("tool_calls"):
                history.append({"role": "assistant", "content": "", "tool_calls": answer["tool_calls"]})

                for call in answer["tool_calls"]:
                    name = call["function"]["name"]
                    arguments = json.loads(call["function"]["arguments"])
                    if is_allowed(name, arguments):
                        result = run_tool(name, arguments)
                    else:
                        result = "Blocked by ALEX's safety rules. Tell Dave this action was blocked."
                    print("   [tool]", name, arguments, "->", result)
                    history.append({"role": "tool", "tool_call_id": call["id"], "content": str(result)})

                continue

            reply = answer["content"]
            history.append({"role": "assistant", "content": reply})
            save_history()
            return reply

    except requests.exceptions.RequestException:
        del history[start:]
        return "My brain isn't responding. Is the server running?"

    del history[start:]
    return "I got stuck in a tool loop, so I stopped."
   

print("ALEX is online. Type 'bye' to quit.")
while True:
    message =  input("You: ")
    if message.lower().strip("? ! . ,")== "bye":
        break
    reply = think(message)
    print("ALEX: ", reply)

print("ALEX: Later!.")