"""
THE CHAT COMPLETIONS API
============================
Needs a real AI_API_KEY to actually call OpenAI - the shape below is
correct and current, but this file will print a clear message and stop if
no key is set, rather than fail with a confusing error.
Run:  python 01_the_chat_completions_api.py
"""

import os

api_key = os.environ.get("AI_API_KEY")
if api_key is None:
    print("No AI_API_KEY set - showing the code shape without calling it.")
    print("""
    from openai import OpenAI

    client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": "You are a friendly cybersecurity assistant who will explain the repository security risks in a simple language."},
            {"role": "user", "content": "Summarise: 2 of 5 repos are over limit."},
        ],
    )

    print(response.choices[0].message.content)
    """)
else:
    import requests

    # This will set the Groq API address
    url = "https://api.groq.com/openai/v1/chat/completions"

    # This will provide the API key for authentication
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    # This will define the AI model and messages
    data = {
        "model": "openai/gpt-oss-20b",
        "messages": [
            {"role": "system", "content": "You are a friendly cybersecurity assistant who will explain the repository security risks in a simple language."},
            {"role": "user", "content": "Summarise: 2 of 5 repos are over limit."}
        ]
    }

    # This will send the request to the Groq API
    response = requests.post(url, headers=headers, json=data, timeout=30)

    # This will check if the request was successful
    response.raise_for_status()

    # This will retrieve and display the assistant's reply
    print(response.json()["choices"][0]["message"]["content"])


# --- Same idea, three fields --------------------------------------------------
# Same API call, three different user prompts.

dataset_prompt = "Summarise: 5 of 99 repositories have more than 100 open issues."  # AI / Data Science
log_prompt = "Explain the potential risks of a repository with 150 open issues."  # Cyber Security
status_prompt = "Suggest a next step for reviewing a repository with unresolved issues."  # IT
print(dataset_prompt, "|", log_prompt, "|", status_prompt)


# --- TRY IT ------------------------------------------------------------------
# 1. If you have a key, set AI_API_KEY and run this file for real.
# 2. Change the "system" message to describe a different assistant
#    personality and see how the reply's tone changes.
# 3. Explain, in one sentence, what the "system" role is for, versus "user".
#The system role which will define how the AI assistant will act and respond, while the user role will give the actual question or request that the AI assitant will need to answer.
