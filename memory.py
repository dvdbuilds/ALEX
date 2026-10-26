import json
import os

FACTS_FILE = "data/facts.json"


def load_facts():
    if os.path.exists(FACTS_FILE):
        with open(FACTS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_fact(fact):
    facts = load_facts()
    facts.append(fact)
    with open(FACTS_FILE, "w", encoding="utf-8") as f:
        json.dump(facts, f, indent=2, ensure_ascii=False)
    return "Remembered."


def facts_as_text():
    facts = load_facts()
    if not facts:
        return ""
    text = "\n\nTHINGS YOU REMEMBER ABOUT DAVE:\n"
    for fact in facts:
        text = text + f"- {fact}\n"
    return text


def trim_history(history, max_chars):
    kept = []
    total = 0

    for message in reversed(history):
        size = len(str(message.get("content") or ""))
        if total + size > max_chars:
            break
        kept.insert(0, message)
        total = total + size

    while kept and kept[0]["role"] != "user":
        kept.pop(0)

    return kept