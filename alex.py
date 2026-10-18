def think(message):
    if message == "hi":
        return "Hello, how are you?"
    elif message == "who are you":
        return "I'm Alex, your virtual assistant."
    else:
        return "I don’t know that one yet."

reply = think("hi")
print("ALEX:", reply)

reply = think("who are you")
print("ALEX:", reply)

reply = think("what's the weather")
print("ALEX:", reply)