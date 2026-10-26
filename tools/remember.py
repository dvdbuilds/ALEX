from memory import save_fact

REMEMBER_TOOL = {
    "type": "function",
    "function": {
        "name": "remember",
        "description": "Save an important, lasting fact about Dave, like his pets, goals, preferences, people in his life, or projects. Only for things worth remembering long-term, not small talk.",
        "parameters": {
            "type": "object",
            "properties": {
                "fact": {"type": "string", "description": "The fact, written as a short sentence, e.g. 'Dave has a pet tiger called Kennedy.'"},
            },
            "required": ["fact"],
        },
    },
}