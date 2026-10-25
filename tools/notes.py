NOTES_FILE = "data/notes.txt"


def save_note(text):
    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(text + "\n")
    return "Note saved."


SAVE_NOTE_TOOL = {
    "type": "function",
    "function": {
        "name": "save_note",
        "description": "Save a note to Dave's notes file. Use when Dave asks you to note, remember or write something down.",
        "parameters": {
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "The note to save"},
            },
            "required": ["text"],
        },
    },
}