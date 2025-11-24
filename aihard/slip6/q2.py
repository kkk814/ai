import datetime
import random

# --- Chatbot Configuration ---
MENU = {
    'coffee': 120,
    'tea': 80,
    'sandwich': 150,
    'cake': 100,
    'water': 20
}

GREETINGS = ["Hello! Welcome to Cafe Gemini. How can I help you today?",
             "Hi there! Welcome to our cafe. What can I get for you?",
             "Good day! Thanks for choosing Cafe Gemini. Feel free to ask for our menu."]

CLOSINGS = ["Thanks for your order! It will be ready in a few minutes.",
            "Great! We'll get that ready for you. Enjoy your meal!",
            "Thank you for ordering with us. Have a wonderful day!"]

# --- Main Chatbot Logic ---
def cafe_chatbot():
    """Main function to run the cafe ordering chatbot."""
    
    # 1. Greet the user
    print(f"Bot: {random.choice(GREETINGS)}")
    
    order = {}
    
    # 2. Start the main conversation loop
    while True:
        # Get user input and convert to lowercase
        user_input = input("You: ").lower()

        # --- Handle different user inputs ---

        # If user asks for the menu
        if "menu" in user_input:
            print("Bot: Of course! Here is our menu:")
            print("--------------------")
            for item, price in MENU.items():
                print(f"- {item.capitalize()}: ₹{price}")
            print("--------------------")
            print("Bot: What would you like to order?")
            continue

        # If user says goodbye or is done
        if any(keyword in user_input for keyword in ["bye", "thanks", "that's all", "done"]):
            break

        # If user wants to order something
        found_item = False
        for item in MENU:
            if item in user_input:
                print(f"Bot: Great choice! One {item} added to your order.")
                # Add item to the order, or increment its quantity
                order[item] = order.get(item, 0) + 1
                found_item = True
        
        if found_item:
            print("Bot: Anything else?")
            continue
            
        # If the bot doesn't understand or the item is not on the menu
        print("Bot: I'm sorry, I don't think we have that on the menu. "
              "You can ask for the 'menu' to see our offerings.")

    # 3. Confirm and close the order
    if not order:
        # If the user didn't order anything
        print("Bot: It looks like you didn't order anything. Have a great day!")
    else:
        # If an order was placed
        print("\nBot: Let me confirm your order.")
        print("--------------------")
        total_cost = 0
        for item, quantity in order.items():
            cost = MENU[item] * quantity
            total_cost += cost
            print(f"- {item.capitalize()} (x{quantity}): ₹{cost}")
        print("--------------------")
        print(f"Your total is: ₹{total_cost}")
        print(f"Bot: {random.choice(CLOSINGS)}")

# --- Run the chatbot ---
if __name__ == "__main__":
    cafe_chatbot()