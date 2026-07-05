# ==============================
# Simple Rule-Based Chatbot
# SyntecxHub AI Internship - Week 2
# ==============================

print("=" * 45)
print("        Welcome to AI Chatbot")
print("=" * 45)
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.\n")

history = []

while True:
    user = input("You: ").lower().strip()

    history.append(f"You: {user}")

    if user in ["hi", "hello", "hey", "good morning", "good evening"]:
        bot = "Hello! Nice to meet you."

    elif user == "help":
        bot = (
            "\nYou can ask me:\n"
            "- hi / hello\n"
            "- how are you\n"
            "- what is ai\n"
            "- who created python\n"
            "- what is github\n"
            "- i have fever\n"
            "- bye"
        )

    elif user == "how are you":
        bot = "I'm doing great! Thanks for asking."

    elif user == "what is ai":
        bot = "Artificial Intelligence is the simulation of human intelligence by machines."

    elif user == "who created python":
        bot = "Python was created by Guido van Rossum."

    elif user == "what is github":
        bot = "GitHub is a platform used to store and manage code repositories."

    elif user == "i have fever":
        cough = input("Bot: Do you also have cough? (yes/no): ").lower()

        history.append(f"Cough: {cough}")

        if cough == "yes":
            bot = "Based on your symptoms, you may have Flu. Please consult a doctor."
        else:
            bot = "Please take rest, drink plenty of water, and monitor your symptoms."

    elif user == "bye":
        bot = "Thank you for chatting with me. Have a wonderful day!"
        print("\nBot:", bot)

        history.append(f"Bot: {bot}")

        with open("conversation.txt", "w") as file:
            for line in history:
                file.write(line + "\n")

        print("\nConversation saved in conversation.txt")
        break

    else:
        bot = "Sorry, I don't understand that. Type 'help' to see what you can ask."

    print("\nBot:", bot)
    print()

    history.append(f"Bot: {bot}")

with open("conversation.txt", "w") as file:
    for line in history:
        file.write(line + "\n")
