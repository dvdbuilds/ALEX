def think(message):
    message = message.lower().strip("? ! . ,")
    if message == "hi":
        return "Hello, how are you?"
    elif message == "who are you":
        return "I'm Alex, your virtual assistant."
    else:
        return "I don’t know that one yet."

print("ALEX is online. Type 'bye' to quit.")
while True:
    message =  input("You: ").lower().strip("? ! . ,")
    if message == "bye":
        break
    reply = think(message)
    print("ALEX: ", reply)

print("ALEX: Later!.")