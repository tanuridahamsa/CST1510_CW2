"""
CONVERSATION HISTORY
=======================
The API is stateless - it remembers nothing between calls unless YOU send
the whole conversation back, every time.
Run:  python 02_conversation_history.py
(needs AI_API_KEY to actually call the API - the shape is correct either way)
"""

import os
import requests

messages = [
    {"role": "system", "content": "You are a friendly cybersecurity assistant who will explain the repository security risks in a simple language."},
]


def ask(api_key, user_text):
    """Append the user's message, call the API, append the reply, return it."""
    messages.append({"role": "user", "content": user_text})

    # This will set the Groq API address
    url = "https://api.groq.com/openai/v1/chat/completions"

    # This will provide the API key for authentication
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    # This will define the model and conversation history
    data = {
        "model": "openai/gpt-oss-20b",
        "messages": messages
    }

    # This will send the request to the Groq API
    response = requests.post(url, headers=headers, json=data, timeout=30)
    response.raise_for_status()

    # This will retrieve the assistant's reply
    reply = response.json()["choices"][0]["message"]["content"]

    # THIS line is why the next call "remembers" this one - without it,
    # every question would be asked with no memory of what came before.
    messages.append({"role": "assistant", "content": reply})

    return reply


api_key = os.environ.get("AI_API_KEY")
if api_key is None:
    print("No AI_API_KEY set - here is the shape without calling it:")
    print("messages starts as:", messages)
    print("each ask() call appends a user message, then the reply, in order")
else:
    print(ask(api_key, "Repository A has 150 open issues. What are the potential risks?"))
    print(ask(api_key, "How can these risks be reduced?"))     # only works BECAUSE
                                                          # of the history above
    print(messages)     # the whole conversation, growing with every turn


# --- TRY IT ------------------------------------------------------------------
# 1. If you have a key, ask a follow-up question that only makes sense
#    given the previous answer, and confirm it works.
# 2. Explain, in one sentence, why the assistant's reply must be added back
#    into messages, not just printed and discarded.
#The assistant's reply will be added back into messages so that the AI assistant can understand the previous conversation and respond correctly to follow-up questions.

# 3. What would happen to a multi-turn conversation if you forgot the
#    "messages.append(...)" line for the assistant's reply?
#If the assistant's reply is not added back into messages, the AI assistant will lose the context of its previous responses, which could cause incorrect or confusing answers to follow-up questions.
