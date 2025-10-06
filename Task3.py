import spacy
import tkinter as tk
from tkinter import scrolledtext

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Intent-based keyword map
intent_keywords = {
    "greeting": ["hello", "hi", "hey", "good morning", "good evening"],
    "name": ["your name", "who are you"],
    "feeling": ["how are you", "how's it going"],
    "creator": ["who made you", "who created you", "your developer"],
    "help": ["help", "support", "assist"],
    "exit": ["bye", "quit", "exit", "goodbye"]
}

# Responses for each intent
responses = {
    "greeting": "Hello! How can I assist you today?",
    "name": "I'm your virtual assistant chatbot.",
    "feeling": "I'm doing well, thank you! How can I help you?",
    "creator": "I was created by a Python developer using spaCy.",
    "help": "You can ask me about my name, how I am, or who created me.",
    "default": "Sorry, I didn’t understand that. Try asking something else.",
    "exit": "Goodbye! Have a great day!"
}

# Detect intent
def get_intent(text):
    text = text.lower()
    for intent, keywords in intent_keywords.items():
        for keyword in keywords:
            if keyword in text:
                return intent
    return "default"

# Handle send button
def send_message():
    user_input = user_entry.get()
    chat_area.insert(tk.END, "You: " + user_input + "\n")
    user_entry.delete(0, tk.END)

    intent = get_intent(user_input)
    bot_response = responses[intent]
    chat_area.insert(tk.END, "Bot: " + bot_response + "\n\n")

    if intent == "exit":
        root.quit()

# Build GUI
root = tk.Tk()
root.title("spaCy ChatBot")
root.geometry("500x600")
root.configure(bg="#f0f0f0")

chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Helvetica", 12))
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

user_entry = tk.Entry(root, font=("Helvetica", 14))
user_entry.pack(padx=10, pady=(0, 10), fill=tk.X)

send_button = tk.Button(root, text="Send", font=("Helvetica", 12), command=send_message)
send_button.pack(pady=(0, 20))

root.mainloop()