from dialogue import HealthcareChatbot


def main():
    bot = HealthcareChatbot()

    print("=" * 45)
    print("       HEALTHCARE RULE-BASED CHATBOT")
    print("=" * 45)
    print("Ask health-related questions.")
    print("Type 'exit' to quit.")

    while True:
        message = input("\nYou: ").strip()

        if message.lower() == "exit":
            print("Bot: Goodbye!")
            break

        response = bot.respond(message)
        print("Bot:", response)


if __name__ == "__main__":
    main()
