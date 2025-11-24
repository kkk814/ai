def get_response(message):
    """Return a simple response based on keywords in the user message."""
    msg = message.lower()

    # Greetings
    if any(word in msg for word in ["hello", "hi", "hey"]):
        return "Hello!  How can I help you today?"

    # Asking about products/services
    elif "product" in msg or "services" in msg:
        return "We offer software development, website design, and maintenance services."

    # Asking about price / cost
    elif "price" in msg or "cost" in msg or "charges" in msg:
        return "Our pricing depends on your requirements. For a basic website, prices start from $200."

    # Asking about working hours
    elif "time" in msg or "working hours" in msg or "open" in msg:
        return "We are open Monday to Friday, 9 AM to 6 PM."

    # Asking about contact / support
    elif "contact" in msg or "support" in msg or "help" in msg:
        return "You can contact our support at support@example.com or call +1-234-567-890."

    # Order status (very simple)
    elif "order" in msg and "status" in msg:
        return "Please provide your order ID, and our team will check the status for you."

    # Goodbye
    elif any(word in msg for word in ["bye", "goodbye", "see you"]):
        return "Goodbye!  Have a great day."

    # Default fallback
    else:
        return "I'm not sure I understand. Could you please rephrase your question?"


def chat():
    print("Customer Support Chatbot")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["bye", "exit", "quit"]:
            print("Bot: Goodbye!  Thanks for chatting with us.")
            break

        bot_reply = get_response(user_input)
        print("Bot:", bot_reply)


if __name__ == "__main__":
    chat()
