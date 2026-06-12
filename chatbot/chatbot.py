# ============================================================
#  Task 4 — Simple Rule-Based Chatbot
#  Concepts: if-elif, functions, loops, input/output
# ============================================================

def get_reply(user_input):
    """Return a predefined reply based on keywords in user_input."""
    text = user_input.lower().strip()

    # --- Greetings ---
    if any(word in text for word in ["hello", "hi", "hey", "howdy", "hiya"]):
        return "Hi there! How can I help you today?"

    # --- How are you ---
    elif any(phrase in text for phrase in ["how are you", "how r you", "you doing"]):
        return "I'm fine, thanks for asking!"

    # --- Farewell ---
    elif any(word in text for word in ["bye", "goodbye", "see you", "later", "take care"]):
        return "Goodbye! Have a great day!"

    # --- Bot name / identity ---
    elif any(word in text for word in ["name", "who are you", "what are you"]):
        return "I'm SimpleBot, a rule-based chatbot!"

    # --- Help ---
    elif any(word in text for word in ["help", "what can you do"]):
        return "I understand greetings, mood questions, farewells, and more. Try me!"

    # --- Thanks ---
    elif any(word in text for word in ["thanks", "thank you", "thx"]):
        return "You're welcome!"

    # --- Good morning ---
    elif any(phrase in text for phrase in ["good morning", "morning"]):
        return "Good morning! Hope you have a fantastic day!"

    # --- Good night ---
    elif any(phrase in text for phrase in ["good night", "night", "sleep"]):
        return "Good night! Sweet dreams!"

    # --- Joke ---
    elif any(word in text for word in ["joke", "funny", "laugh"]):
        return "Why do Python developers wear glasses? Because they can't C!"

    # --- Default / fallback ---
    else:
        return "Sorry, I didn't understand that. Try saying 'hello', 'how are you', or 'bye'!"


def run_chatbot():
    """Main loop — keeps chatting until the user says bye."""
    print("=" * 45)
    print("   SimpleBot — Rule-Based Chatbot")
    print("   (type 'bye' or 'quit' to exit)")
    print("=" * 45)
    print("Bot: Hello! I'm SimpleBot. Say something!\n")

    while True:
        user_input = input("You: ").strip()

        if not user_input:          # skip empty lines
            continue

        reply = get_reply(user_input)
        print(f"Bot: {reply}\n")

        # Exit condition — stop the loop on farewell keywords
        if any(word in user_input.lower() for word in ["bye", "goodbye", "quit", "exit"]):
            break


# ── Entry point ──────────────────────────────────────────────
if __name__ == "__main__":
    run_chatbot()
