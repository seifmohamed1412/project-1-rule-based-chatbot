knowledge_base = {
    "greetings": [
        "hello", "hi", "hey", "greetings", "good morning", "good evening", "good afternoon"
    ],

    "farewells": [
        "bye", "goodbye", "see you later", "exit", "quit", "farewell", "catch you later"
    ],

    "how_are_you": [
        "how are you", "how's it going", "what's up", "how do you feel", "are you okay"
    ],

    "name": [
        "what's your name", "who are you", "what are you", "tell me your name"
    ],

    "help": [
        "help", "what can you do", "how can you assist me", "what are your features"
    ],

    "weather": [
        "how is the weather", "weather", "is it raining", "is it sunny"
    ],

    "joke": [
        "tell me a joke", "make me laugh", "joke"
    ],

    "thanks": [
        "thanks", "thank you", "thx", "appreciate it"
    ],

    "time": [
        "what time is it", "current time", "tell me the time"
    ],

    "identity": [
        "are you human", "are you ai", "what are you exactly"
    ]
}

responses = {
    "greetings": "Hello! 😊 How can I help you today?",
    
    "farewells": "Goodbye! 👋 Have a great day!",
    
    "how_are_you": "I'm just code, but I'm running perfectly fine! Thanks for asking 😊",
    
    "name": "I'm a rule-based chatbot built using Python.",
    
    "help": "I can chat with you, answer simple questions, tell jokes, and respond to basic inputs.",
    
    "weather": "I can't access real-time weather, but I hope it's nice where you are! ☀️",
    
    "joke": "Why do programmers prefer dark mode? Because light attracts bugs! 😄",
    
    "thanks": "You're welcome! 😊 Happy to help.",
    
    "time": "I can't check real time, but your system clock can help you with that ⏰",
    
    "identity": "I'm an AI chatbot built using rule-based logic (no machine learning yet)."
}

while True:
    user_input = input("You:").strip().lower()
    matched = False
    if user_input in knowledge_base["farewells"]:
        print("Bot:", responses["farewells"])
        break
    
    for intent, phrases in knowledge_base.items():
        if user_input in phrases:
            print("Bot:", responses[intent])
            matched = True
            break
    if not matched:
        print("Bot: I'm sorry, I didn't understand that.")