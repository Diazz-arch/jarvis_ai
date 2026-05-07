import json
import os
from groq import Groq
from config import API_KEY

client = Groq(api_key=API_KEY)

user_name = "User"

def get_memory_file():
    return f"memory_{user_name}.json"

def load_memory():
    file = get_memory_file()
    if os.path.exists(file):
        with open(file, "r") as f:
            return json.load(f)
    return []

def save_memory(history):
    file = get_memory_file()
    with open(file, "w") as f:
        json.dump(history, f)

conversation_history = []

def set_user_name(name):
    global user_name, conversation_history
    user_name = name
    conversation_history = load_memory()

    if not conversation_history:
        conversation_history = [
            {
                "role": "system",
                "content": f"""
Your name is Jarvis.

You are a smart AI assistant with voice capability.

- Match user's language (Indonesian or English)
- Be friendly, chill, like a close friend

User name is {user_name}
"""
            }
        ]

def get_response(user_input):
    global conversation_history

    try:
        conversation_history.append({
            "role": "user",
            "content": user_input
        })

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=conversation_history
        )

        reply = response.choices[0].message.content

        conversation_history.append({
            "role": "assistant",
            "content": reply
        })

        save_memory(conversation_history)

        return reply

    except Exception as e:
        return f"[ERROR]: {str(e)}"