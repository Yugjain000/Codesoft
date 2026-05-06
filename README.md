# Codesoft Project 1 

# Rule-Based Chatbot

A simple, interactive command-line chatbot built with Python. This project demonstrates basic natural language processing (NLP) and conversation flow using pattern matching and predefined rules. It was created as part of a Codesoft task.

## Features

- **Pattern Matching:** Uses Python's `re` (regular expressions) library to identify user intent based on keywords and phrases.
- **Predefined Rules:** Responds to greetings, inquiries about its identity, "how are you" questions, and time checks.
- **Conversation History:** Automatically saves all chat interactions (both user and bot messages) to a local `past_conversation.txt` file, categorized by session timestamps.
- **Continuous Loop:** Runs in a continuous conversational loop until the user decides to exit.

## Prerequisites

- Python 3.x installed on your system.
- No external dependencies are required; it uses only standard built-in Python libraries (`re`, `datetime`, `os`).

## How to Run

1. Open your terminal or command prompt.
2. Navigate to the project directory:
   ```bash
   cd c:\Users\Asus\Desktop\Codesoft\chatbot
   ```
3. Run the Python script:
   ```bash
   python chatbot.py
   ```

## Example Usage

```text
==================================================
             Rule-Based Chatbot
==================================================
Chat history is being saved to 'past_conversation.txt'.
Type 'quit' or 'exit' to stop the chat.

Bot: Hi there! I'm ready to chat.
You: Hello!
Bot: Hello! How can I help you today?
You: what is your name?
Bot: I am a simple rule-based chatbot created for a Codesoft task.
You: what time is it?
Bot: The current time is 06:45 PM.
You: quit
Bot: Goodbye! Shutting down.
```

## How It Works

The chatbot takes the user's string input, converts it to lowercase, and strips whitespace. It then sequentially checks the input against a series of regular expression patterns:
1. **Greetings:** Looks for `hi`, `hello`, `hey`, etc.
2. **Status Check:** Looks for `how are you`.
3. **Identity:** Looks for questions asking for its name.
4. **Capabilities:** Looks for `help` or `what can you do`.
5. **Time:** Looks for the word `time`.
6. **Farewell:** Looks for `bye`, `goodbye`, `see you`.
