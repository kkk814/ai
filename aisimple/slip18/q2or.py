# --- Bot's Knowledge Base ---
# This dictionary maps intents to keywords and a response.
FAQ_DATABASE = {
    "admissions": {
        "keywords": ["admission", "apply", "application", "requirements", "join"],
        "response": "Admissions for the 2026 academic year will open on November 1st, 2025. "
                    "You can find all requirements, deadlines, and the application portal on our website: "
                    "www.geminiuniversity.edu/admissions"
    },
    "registration": {
        "keywords": ["register", "course", "enroll", "subjects", "classes"],
        "response": "Course registration for the upcoming semester begins on January 5th, 2026. "
                    "Please log in to the student portal to view available courses and register. "
                    "For any issues, contact your academic advisor."
    },
    "contact": {
        "keywords": ["contact", "phone", "address", "location", "email"],
        "response": "You can contact the university administration via:\n"
                    "- Phone: +91 20 1234 5678\n"
                    "- Email: contact@geminiuniversity.edu\n"
                    "- Address: 123 University Road, Pune, Maharashtra, India"
    },
    "greeting": {
        "keywords": ["hello", "hi", "hey"],
        "response": "Hello! How can I assist you today?"
    },
    "goodbye": {
        "keywords": ["bye", "thanks", "thank you", "done"],
        "response": "You're welcome! Have a great day. Feel free to ask if you have more questions."
    }
}

def university_faq_bot():
    """Main function to run the university FAQ chatbot."""
    
    # 1. Greet the user and provide guidance
    print("Bot: Hello! I am the Gemini University FAQ Bot. ")
    print("Bot: You can ask me about admissions, course registration, or contact details.")
    
    # 2. Start the main conversation loop
    while True:
        user_input = input("You: ").lower()
        
        # Check for a goodbye message to exit the loop
        if any(keyword in user_input for keyword in FAQ_DATABASE["goodbye"]["keywords"]):
            print(f"Bot: {FAQ_DATABASE['goodbye']['response']}")
            break

        # 3. Match user input to an intent in the knowledge base
        found_match = False
        for intent, data in FAQ_DATABASE.items():
            # Check if any keyword for this intent is in the user's input
            if any(keyword in user_input for keyword in data["keywords"]):
                print(f"Bot: {data['response']}")
                found_match = True
                break # Stop searching once a match is found
        
        # 4. Fallback response if no match is found
        if not found_match:
            print("Bot: I'm sorry, I can only answer questions about admissions, course registration, or contact details.")
            print("Bot: Please try asking your question differently or use one of those keywords.")

# --- Run the chatbot ---
if __name__ == "__main__":
    university_faq_bot()