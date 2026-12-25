"""
USING GROQ INSTEAD OF OPENAI
================================
Groq offers a free tier and accepts the same requests as OpenAI, so the same
openai library works. Only two values change: base_url and the model name.
Needs a Groq key in the AI_API_KEY environment variable. Without one, this file
prints the code and stops.
Run:  python 03_using_groq.py
"""

import os
import requests

api_key = os.environ.get("AI_API_KEY")

if api_key is None:
    print("No AI_API_KEY set - nothing was sent. The code would be:")
    print("""
    client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": "Explain why monitoring open issues in a repository is important in one sentence."}],
    )
    print(response.choices[0].message.content)
    """)
else:
    # This will set the Groq API address
    url = "https://api.groq.com/openai/v1/chat/completions"

    # This will provide the API key for authentication
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    # This will define the AI model and user message
    data = {
        "model": "openai/gpt-oss-20b",
        "messages": [
            {"role": "user", "content": "Explain why monitoring open issues in a repository is important in one sentence."}
        ]
    }

    # This will send the request to the Groq API
    response = requests.post(url, headers=headers, json=data, timeout=30)

    # This will check if the request was successful
    response.raise_for_status()

    # This will retrieve and display the assistant's reply
    print(response.json()["choices"][0]["message"]["content"])


# --- TRY IT ------------------------------------------------------------------
# 1. Remove base_url and change the model to "gpt-4o-mini" to use OpenAI instead.
#    Nothing else in the program changes.
# 2. If you see a "model not found" error, model names change over time. Check
#    the provider's current model list and use a current name.
#If a model is not found an error will appear, I will check the provider's current model list and change the model name with an available model.