def get_response(message):
    message = message.lower().strip()
    if "hello" in message or message == "hi":
        return "Hi!"
    elif "how are you" in message:
        return "I'm fine, thanks!"
    elif "your name" in message:
        return "I'm CodeBot, a simple Python chatbot."
    elif "help" in message:
        return "Try saying: hello, how are you, or bye."
    elif "bye" in message:
        return "Goodbye!"
    return "Sorry, I don't understand that."


def main():
    print("CodeBot: Hello! Type 'bye' to exit.")
    while True:
        user = input("You: ")
        reply = get_response(user)
        print("CodeBot:", reply)
        if "bye" in user.lower():
            break


if __name__ == "__main__":
    main()
