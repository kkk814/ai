# --- Bot Configuration ---
CLINIC_NAME = "Gemini Health Clinic"
CLINIC_HOURS = "Monday to Friday, 9:00 AM to 5:00 PM"
CLINIC_ADDRESS = "123 AI Avenue, Pune, Maharashtra"
TIME_SLOTS = ["10:00 AM", "11:00 AM", "2:00 PM", "3:00 PM", "4:00 PM"]

def healthcare_appointment_bot():
    """Main function to run the healthcare appointment chatbot."""
    
    # 1. Greet the user and present options
    print(f"Bot: Hello! Welcome to {CLINIC_NAME}. ")
    print("Bot: I can help you with the following:")
    print("- Book an appointment")
    print("- Check our clinic hours")
    print("- Find our address")
    print("\nBot: What would you like to do today?")
    
    # 2. Start the main conversation loop
    while True:
        # Get user input and convert to lowercase for easy matching
        user_input = input("You: ").lower()

        # --- Intent 1: Book an Appointment ---
        if "book" in user_input or "appointment" in user_input:
            print("Bot: Sure, I can help you book an appointment.")
            
            # Get patient details
            patient_name = input("Bot: What is the patient's full name? \nYou: ")
            desired_day = input(f"Bot: What day would you like to book, {patient_name}? (e.g., Today, Tomorrow, Monday) \nYou: ")
            
            # Show available time slots
            print("Bot: Great. Here are the available time slots for that day:")
            for i, slot in enumerate(TIME_SLOTS):
                print(f"  {i+1}. {slot}")
            
            # Get user's choice
            try:
                choice = int(input("Bot: Please select a time slot by number (e.g., 2). \nYou: "))
                if 1 <= choice <= len(TIME_SLOTS):
                    chosen_slot = TIME_SLOTS[choice - 1]
                    # Confirm appointment
                    print("\n--- APPOINTMENT CONFIRMED ---")
                    print(f"Patient: {patient_name}")
                    print(f"Day: {desired_day.capitalize()}")
                    print(f"Time: {chosen_slot}")
                    print(f"Clinic: {CLINIC_NAME}")
                    print("-----------------------------")
                    print("Bot: Your appointment is confirmed. We look forward to seeing you!")
                    break # End the conversation after successful booking
                else:
                    print("Bot: That's not a valid number. Please try booking again.")
            except ValueError:
                print("Bot: That's not a valid number. Please try booking again.")
            continue

        # --- Intent 2: Check Clinic Hours ---
        elif "hours" in user_input or "time" in user_input:
            print(f"Bot: Our clinic hours are: {CLINIC_HOURS}.")
            print("Bot: Is there anything else I can help you with?")
            continue
            
        # --- Intent 3: Find Address ---
        elif "address" in user_input or "location" in user_input:
            print(f"Bot: You can find us at: {CLINIC_ADDRESS}.")
            print("Bot: Is there anything else I can help you with?")
            continue
            
        # --- Intent 4: End Conversation ---
        elif "bye" in user_input or "thank" in user_input or "that's all" in user_input:
            print(f"Bot: You're welcome! Thank you for contacting {CLINIC_NAME}. Have a healthy day!")
            break
            
        # --- Fallback: If bot doesn't understand ---
        else:
            print("Bot: I'm sorry, I didn't understand that. You can ask me to 'book an appointment', "
                  "check 'hours', or find our 'address'.")

# --- Run the chatbot ---
if __name__ == "__main__":
    healthcare_appointment_bot()