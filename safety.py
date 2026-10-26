PERMISSIONS = {
    "calculate": "auto",
    "save_note": "ask",
    "evaluate": "auto",
    "fetch": "ask",
    "remember": "auto",
}


def is_allowed(name, arguments):
    level = PERMISSIONS.get(name, "deny")

    if level == "auto":
        return True

    if level == "ask":
        print("   ALEX wants to use", name, "with", arguments)
        answer = input("   Allow? (y/n): ")
        return answer.lower().strip() == "y"

    return False