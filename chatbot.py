from datetime import datetime

print(" AI Chatbot Started!")
print("Type 'bye' to exit.\n")

responses = {
    "hi": "Hello! How can I help you today?",
    "hello": "Hello! How can I help you today?",
    "hey": "Hello! How can I help you today?",
    "what is your name": "I am a Rule-Based AI Chatbot.",
    "how are you": "I am fine. Thank you for asking!",
    "what is ai": "AI stands for Artificial Intelligence, which allows machines to think and learn.",
    "guess my future": "I predict you'll become better at programming with practice!",
    "thank you": "You're welcome!",
    "thanks": "You're welcome!"
}

while True:
    user_input = input("You: ").lower()

    if user_input in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a nice day.")
        break

    elif user_input == "time":
        print("Bot: Current time is", datetime.now().strftime("%H:%M:%S"))

    elif user_input == "date":
        print("Bot: Today's date is", datetime.now().strftime("%d-%m-%Y"))

    elif user_input == "help":
        print("\nAvailable Commands:")
        print("- hi")
        print("- hello")
        print("- what is your name")
        print("- how are you")
        print("- what is ai")
        print("- guess my future")
        print("- time")
        print("- date")
        print("- thank you")
        print("- bye")

    elif user_input in responses:
        print("Bot:", responses[user_input])

    else:
        print("Bot: Sorry, I don't understand that.")