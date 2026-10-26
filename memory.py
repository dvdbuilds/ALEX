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