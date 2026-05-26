import time
import random
import os

# Enable ANSI colors for Windows terminal
os.system("color")

# ANSI Color Codes to make the chat visually appealing
USER_COLOR = "\033[94m"    # Blue for user
BOT_COLOR = "\033[92m"     # Green for ChatBot
SYSTEM_COLOR = "\033[93m"  # Yellow for system messages
RESET_COLOR = "\033[0m"    # Resets the color back to normal

def get_bot_response(user_input, user_name):
    """
    Determines the chatbot's response based on predefined rules.
    """
    cleaned_input = user_input.strip().lower()

    if cleaned_input in ["hello", "hi", "hey", "greetings"]:
        responses = [
            f"Hello there, {user_name}! How can I help you today?",
            f"Hi {user_name}! It's great to see you.",
            f"Hey {user_name}! What's on your mind?"
        ]
        return random.choice(responses)
    
    elif cleaned_input in ["how are you", "how are you doing"]:
        return "I'm just a few lines of Python code, but I'm doing perfectly fine! How are you?"
    
    elif cleaned_input in ["what is your name", "who are you"]:
        return "I am ChatBot 2.0! A simple, upgraded rule-based assistant.Build for Code Alpha task - 4."
    
    elif "joke" in cleaned_input:
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
            "There are 10 types of people in the world: those who understand binary, and those who don't."
        ]
        return random.choice(jokes)

    elif "weather" in cleaned_input:
        return "I don't have internet access, but I hope it's sunny wherever you are!"

    elif cleaned_input in ["help", "what can you do", "options"]:
        return "I can chat with you! Try saying 'hi', asking for a 'joke', asking about the 'weather', or say 'bye' to exit."
    
    elif cleaned_input in ["bye", "goodbye", "exit", "quit"]:
        return f"Goodbye, {user_name}! Have a wonderful day!"
    
    else:
        return "Sorry, I don't quite understand that. Type 'help' to see what I can talk about."

def start_chat():
    """
    Main function to run the upgraded conversation loop.
    """
    print(f"{SYSTEM_COLOR}========================================{RESET_COLOR}")
    print(f"{SYSTEM_COLOR}        🤖 Welcome to ChatBot 2.0 🤖     {RESET_COLOR}")
    print(f"{SYSTEM_COLOR}========================================{RESET_COLOR}")
    
    print(f"{BOT_COLOR}ChatBot: Hello! Before we start, what is your name?{RESET_COLOR}")
    
    # User input using User Color
    user_name = input(f"{USER_COLOR}You: {RESET_COLOR}").strip()
    
    if not user_name:
        user_name = "Friend"
        
    print(f"\n{BOT_COLOR}ChatBot: Nice to meet you, {user_name}! Let's chat. (Type 'bye' to exit){RESET_COLOR}\n")
    
    while True:
        # User prompt with blue color
        user_message = input(f"{USER_COLOR}{user_name}: {RESET_COLOR}")
        
        if not user_message.strip():
            print(f"{BOT_COLOR}ChatBot: Please type something!{RESET_COLOR}")
            continue

        time.sleep(0.6)
        response = get_bot_response(user_message, user_name)
        
        # Bot response with green color
        print(f"{BOT_COLOR}ChatBot: {response}{RESET_COLOR}")
        
        if user_message.strip().lower() in ["bye", "goodbye", "exit", "quit"]:
            break

if __name__ == "__main__":
    start_chat()
