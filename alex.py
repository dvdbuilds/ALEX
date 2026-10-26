import json
import os
import requests
from tools.registry import TOOLS, run_tool
from safety import is_allowed
from memory import trim_history
from memory import facts_as_text
from ears import listen
from mouth import speak



URL = "http://127.0.0.1:8080/v1/chat/completions"
HISTORY_FILE = "data/history.json"
MAX_HISTORY_CHARS = 40000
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



def ask_brain(deep):
    letter = {
        "messages": [{"role": "system", "content": IDENTITY + facts_as_text()}] + trim_history(history, MAX_HISTORY_CHARS),
        "tools": TOOLS,
        "chat_template_kwargs": {"enable_thinking": deep},
    }
    response = requests.post(URL, json=letter, timeout=120)
    return response.json()["choices"][0]["message"]


def think(message, deep=True):
    start = len(history)
    history.append({"role": "user", "content": message})

    try:
        for attempt in range(MAX_TOOL_ROUNDS):
            answer = ask_brain(deep)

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

            reply = answer["content"].split("</think>")[-1].strip()
            history.append({"role": "assistant", "content": reply})
            save_history()
            return reply

    except requests.exceptions.RequestException:
        del history[start:]
        return "My brain isn't responding. Is the server running?"

    del history[start:]
    return "I got stuck in a tool loop, so I stopped."
   

VOICE_MODE = input("   voice mode? (y/n): ")

print("ALEX is online. Say or type 'bye' to quit.")

while True:
    if VOICE_MODE:
        message = listen()
        print("You:", message)
    else:
        message = input("You: ")

    if not message:
        continue

    if message.lower().strip(" ?!.,") == "bye":
        break

    deep = True
    if message.lower().startswith("fast:"):
        deep = False
        message = message[5:].strip()

    reply = think(message, deep)
    print("ALEX:", reply)

    if VOICE_MODE:
        speak(reply)

print("ALEX: Later.")
if VOICE_MODE:
    speak("Later.")