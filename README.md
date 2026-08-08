# Task 2: Basic Chatbot

## 📌 Overview

This project is a simple **rule-based chatbot** built using Python.

The chatbot accepts user input such as:

* `hello`
* `hi`
* `how are you`
* `bye`

It then provides a predefined response based on the user's input.

This project demonstrates basic Python concepts such as **functions, if-elif statements, loops, input, and output**.

## 🎯 Goal

Build a simple chatbot that:

1. Takes input from the user.
2. Normalizes the input by removing extra spaces and converting it to lowercase.
3. Matches the input with predefined rules.
4. Returns an appropriate response.
5. Continues chatting until the user enters `bye`.

## 🛠️ Technologies Used

* **Python 3**
* `if-elif-else`
* Functions
* `while` loop
* `input()` and `print()`
* String methods: `strip()` and `lower()`

## 📂 Project Structure

```text
Task-4-Basic-Chatbot/
│
├── chatbot.py
└── README.md
```

## 💻 How It Works

The `get_response()` function processes the user's input and returns a predefined reply.

### Example rules

| User Input    | Chatbot Response                      |
| ------------- | ------------------------------------- |
| `hello`       | `Hi!`                                 |
| `hi`          | `Hi!`                                 |
| `how are you` | `I'm fine, thanks!`                   |
| `bye`         | `Goodbye!`                            |
| Empty input   | `Please type something.`              |
| Other input   | `Sorry, I don't understand that yet.` |

The `run_chatbot()` function uses a `while` loop to keep the conversation running until the user enters `bye`.

## ▶️ How to Run

### 1. Make sure Python is installed

Check your Python version:

```bash
python --version
```

or:

```bash
python3 --version
```

### 2. Run the chatbot

Open a terminal in the project directory and run:

```bash
python chatbot.py
```

## 🧪 Example Output

```text
Chatbot: Hello! Type 'bye' anytime to end the chat.

You: hello
Chatbot: Hi!

You: how are you
Chatbot: I'm fine, thanks!

You: what is your name
Chatbot: Sorry, I don't understand that yet.

You: bye
Chatbot: Goodbye!
```

## 📚 Key Concepts Learned

### Functions

The project uses functions to organize the chatbot logic:

```python
def get_response(user_input):
```

and:

```python
def run_chatbot():
```

### Conditional Statements

The chatbot uses `if`, `elif`, and `else` to decide which response to return.

### Loops

A `while True` loop keeps the chatbot running until the user types `bye`.

### String Normalization

The following converts input into a consistent format:

```python
text = user_input.strip().lower()
```

This means inputs such as `Hello`, `HELLO`, and `hello` can all be handled as `hello`.

## 🚀 Possible Improvements

The chatbot can be expanded by adding:

* More questions and responses
* User name recognition
* More flexible keyword matching
* A menu of available commands
* Random responses
* Conversation history
* A graphical user interface (GUI)

## 👨‍💻 Author

**Shaik Srinivas**

---

⭐ This project is part of a Python learning series focused on building basic programming skills.
