import re
import datetime
import os

# File to save the conversation
HISTORY_FILE = "past_conversation.txt"

def save_chat(speaker, message):
    """Saves the chat message to the history file."""
    with open(HISTORY_FILE, "a", encoding="utf-8") as f:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] {speaker}: {message}\n")

def get_response(user_input):
    """Determines the appropriate response based on predefined rules."""
    user_input = user_input.lower().strip()
    
    # Rule 1: Greetings
    if re.search(r'\b(hi|hello|hey|greetings|what\'s up|whats up)\b', user_input):
        return "Hello! How can I help you today?"
        
    # Rule 2: How are you
    elif re.search(r'\bhow are you\b', user_input):
        return "I'm just a simple rule-based bot, but I'm functioning perfectly! How about you?"
        
    # Rule 3: Identity / Name
    elif re.search(r'\bwhat is your name\b|\bwho are you\b|\byour name\b', user_input):
        return "I am a simple rule-based chatbot created for a Codesoft task."
        
    # Rule 4: Capabilities
    elif re.search(r'\bwhat can you do\b|\bhelp\b', user_input):
        return "I can answer simple questions based on predefined rules. Try saying hello, asking my name, or asking the time. Type 'quit' or 'exit' to leave."
        
    # Rule 5: Time
    elif re.search(r'\btime\b', user_input):
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."
        
    # Rule 6: Farewell
    elif re.search(r'\b(bye|goodbye|see you|cya)\b', user_input):
        return "Goodbye! Have a great day!"
        
    # Default Rule: Fallback
    else:
        return "I'm sorry, I don't understand that. My responses are limited by simple predefined rules. Could you rephrase?"

def main():
    print("==================================================")
    print("             Rule-Based Chatbot")
    print("==================================================")
    print(f"Chat history is being saved to '{HISTORY_FILE}'.")
    print("Type 'quit' or 'exit' to stop the chat.\n")
    
    # Initial save to mark a new session
    with open(HISTORY_FILE, "a", encoding="utf-8") as f:
        f.write("\n--- New Session: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " ---\n")
        
    # Initial greeting
    initial_greeting = "Hi there! I'm ready to chat."
    print(f"Bot: {initial_greeting}")
    save_chat("Bot", initial_greeting)
    
    while True:
        try:
            user_input = input("You: ")
            
            if not user_input.strip():
                continue
                
            save_chat("User", user_input)
            
            # Check for exit commands
            if user_input.lower().strip() in ['quit', 'exit']:
                response = "Goodbye! Shutting down."
                print(f"Bot: {response}")
                save_chat("Bot", response)
                break
                
            # Get and print response
            response = get_response(user_input)
            print(f"Bot: {response}")
            save_chat("Bot", response)
            
        except (KeyboardInterrupt, EOFError):
            print("\nBot: Goodbye!")
            save_chat("Bot", "Goodbye! (Interrupted)")
            break

if __name__ == "__main__":
    main()
