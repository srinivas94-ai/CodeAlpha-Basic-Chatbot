"""
TASK 4: Basic Chatbot
Goal: Build a simple rule-based chatbot.

Scope:
- Input from user like: "hello", "how are you", "bye".
- Predefined replies like: "Hi!", "I'm fine, thanks!", "Goodbye!".

Key Concepts Used: if-elif, functions, loops, input/output
"""


def get_response(user_input):
    """
    Takes the user's raw input, normalizes it, and returns
    a predefined reply using if-elif rules.
    """
    text = user_input.strip().lower()

    if text == "hello" or text == "hi":
        return "Hi!"
    elif text == "how are you":
        return "I'm fine, thanks!"
    elif text == "bye":
        return "Goodbye!"
    elif text == "":
        return "Please type something."
    else:
        return "Sorry, I don't understand that yet."


def run_chatbot():
    """
    Main loop: keeps asking the user for input and printing
    the chatbot's reply until the user says 'bye'.
    """
    print("Chatbot: Hello! Type 'bye' anytime to end the chat.")

    while True:
        user_input = input("You: ")
        reply = get_response(user_input)
        print("Chatbot:", reply)

        if user_input.strip().lower() == "bye":
            break


if __name__ == "__main__":
    run_chatbot()