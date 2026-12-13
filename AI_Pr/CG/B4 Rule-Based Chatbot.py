
# B4: Simple Chatbot

while True:

    msg = input("You: ").lower()

    if msg == "hello" or msg == "hi":
        print("Bot: Hello!")

    elif msg == "how are you":
        print("Bot: I am fine.")

    elif msg == "your name":
        print("Bot: I am AI Chatbot.")

    elif msg == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")
