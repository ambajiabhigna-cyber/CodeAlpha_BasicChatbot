
# SIMPLE PYTHON CHATBOT

responses = {
    "hello": "Hello! How are you?",
    "hi": "Hello! Nice to meet you!",
    "hey": "Hey! How can I help you?",
    "how are you": "I am doing great! Thank you.",
    "what is your name": "My name is Python Bot.",
    "who are you": "I am a simple chatbot created using Python.",
    "what can you do": "I can answer simple questions.",
    "what is python": "Python is a popular programming language.",
    "who created python": "Python was created by Guido van Rossum.",
    "good morning": "Good morning! Have a wonderful day!",
    "good night": "Good night! Sweet dreams!",
    "thank you": "You're welcome!",
    "thanks": "You're welcome!",
    "thankyou": "You're welcome!",
    "tell me a joke": "Why do programmers prefer dark mode? Because light attracts bugs!",
    "how old are you": "I am a chatbot. I don't have an age!"
}


def chatbot():
    print("\n===== PYTHON CHATBOT =====")
    print("Hello! I am Python Bot.")
    print("You can ask me simple questions.")
    print("Type 'bye' to exit.")

    while True:
        user = input("\nYou: ").strip().lower()

        if user in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! Have a nice day.")
            break

        reply = responses.get(
            user,
            "Sorry, I don't understand that. Please try another question."
        )

        print("Bot:", reply)


chatbot()
