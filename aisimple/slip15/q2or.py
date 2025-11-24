import datetime

# --- Bot Configuration ---
RESTAURANT_NAME = "The Golden Spoon"
TIME_SLOTS = ["6:00 PM", "7:00 PM", "8:00 PM", "9:00 PM"]
MENU = {
    "Starters": {
        "Garlic Bread": 250,
        "Tomato Soup": 200,
        "Spring Rolls": 275
    },
    "Main Course": {
        "Veg Biryani": 450,
        "Paneer Butter Masala": 400,
        "Margherita Pizza": 550
    },
    "Desserts": {
        "Chocolate Brownie": 180,
        "Cheesecake": 220
    }
}

def restaurant_reservation_bot():
    """Main function to run the restaurant reservation chatbot."""
    
    # 1. Greet the user and present options
    print(f"Bot: Hello! Welcome to {RESTAURANT_NAME}. ")
    print("Bot: I can help you with the following:")
    print("- Make a reservation")
    print("- Show you the menu")
    print("\nBot: What would you like to do?")
    
    # 2. Start the main conversation loop
    while True:
        # Get user input and convert to lowercase
        user_input = input("You: ").lower()

        # --- Intent 1: Make a Reservation ---
        if any(keyword in user_input for keyword in ["reservation", "book", "table"]):
            print("Bot: Great! I can help you with that.")
            
            # Get reservation details
            guest_name = input("Bot: May I have your name for the reservation? \nYou: ")
            
            try:
                party_size = int(input(f"Bot: How many people will be in your party, {guest_name}? \nYou: "))
            except ValueError:
                print("Bot: That doesn't seem to be a valid number. Please try making a reservation again.")
                continue

            # Handle date input
            date_input = input("Bot: What date would you like to book? (e.g., 'today', 'tomorrow', or 'October 3') \nYou: ").lower()
            today = datetime.date(2025, 10, 1)
            if "today" in date_input:
                reservation_date = today.strftime("%A, October %d, %Y")
            elif "tomorrow" in date_input:
                tomorrow = today + datetime.timedelta(days=1)
                reservation_date = tomorrow.strftime("%A, October %d, %Y")
            else:
                reservation_date = date_input.capitalize() # Assume user enters a specific date

            # Show available time slots
            print("Bot: Understood. Here are the available time slots:")
            for i, slot in enumerate(TIME_SLOTS):
                print(f"  {i+1}. {slot}")
            
            try:
                choice = int(input("Bot: Please select a time slot by number. \nYou: "))
                if 1 <= choice <= len(TIME_SLOTS):
                    chosen_slot = TIME_SLOTS[choice - 1]
                    # Confirm reservation
                    print("\n--- RESERVATION CONFIRMED ---")
                    print(f"Name: {guest_name}")
                    print(f"Party Size: {party_size} guests")
                    print(f"Date: {reservation_date}")
                    print(f"Time: {chosen_slot}")
                    print("-----------------------------")
                    print(f"Bot: Thank you, {guest_name}! Your table is booked. We look forward to seeing you.")
                    break # End conversation
                else:
                    print("Bot: That's not a valid choice. Let's try making the reservation again.")
            except ValueError:
                print("Bot: That's not a valid number. Let's try making the reservation again.")
            continue

        # --- Intent 2: Show Menu ---
        elif "menu" in user_input:
            print("Bot: Of course! Here is our menu:")
            for category, items in MENU.items():
                print(f"\n--- {category} ---")
                for item, price in items.items():
                    print(f"- {item}: ₹{price}")
            print("\nBot: Is there anything else I can help you with?")
            continue
            
        # --- Intent 3: End Conversation ---
        elif any(keyword in user_input for keyword in ["bye", "thank", "that's all"]):
            print(f"Bot: You're welcome! Thank you for contacting {RESTAURANT_NAME}. Have a great day!")
            break
            
        # --- Fallback: If bot doesn't understand ---
        else:
            print("Bot: I'm sorry, I didn't understand. You can ask to 'make a reservation' or see the 'menu'.")

# --- Run the chatbot ---
if __name__ == "__main__":
    restaurant_reservation_bot()