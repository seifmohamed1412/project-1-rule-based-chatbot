# Rule-Based AI Chatbot

## Project Overview

This project is a simple rule-based AI chatbot developed in Python. The chatbot responds to predefined user inputs using conditional logic and a knowledge base of intents and responses.

The project demonstrates fundamental artificial intelligence concepts such as decision-making, pattern matching, input processing, and conversational interaction without using machine learning.

---

## Features

* Continuous conversation loop using `while`
* Handles greetings and farewells
* Input sanitization using `strip()` and `lower()`
* Knowledge base containing multiple intents and responses
* Fallback response for unknown inputs
* Clean exit strategy using exit commands
* Easy to extend with additional intents and responses

---

## Technologies Used

* Python 3

---

## Project Structure

```text
Project-1-Rule-Based-Chatbot/
│
├── chatbot.py        # Main chatbot program
├── README.md         # Project documentation
└── .gitignore        # Git ignore configuration
```

---

## How It Works

1. The chatbot continuously waits for user input.
2. User input is sanitized by removing extra spaces and converting text to lowercase.
3. The chatbot searches the knowledge base for a matching intent.
4. If a match is found, the corresponding response is displayed.
5. If no match is found, a fallback response is returned.
6. The chatbot exits when the user enters an exit command.

---

## Example Interaction

```text
You: hello
Bot: Hello! How can I assist you today?

You: what is your name
Bot: I'm a helpful assistant. You can call me whatever you like!

You: bye
Bot: Goodbye! Have a great day!
```

---

## Learning Objectives

This project was created to practice:

* Control flow
* Conditional statements
* Loops
* Dictionaries and lists
* Input validation and sanitization
* Basic AI chatbot concepts

---

## Author

Seif

Virtual Internship – Artificial Intelligence Track
