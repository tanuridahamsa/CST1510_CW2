import os
import streamlit as st
import pandas as pd

from app_model.ai import AI_PROVIDER, ask_ai
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Ask AI", layout="wide")
require_login()     #This will ensure that only logged-in users can access this page


def find_api_key():
    """Look in an environment variable first, then in .streamlit/secrets.toml."""
    key = os.environ.get("AI_API_KEY")     #This will retrieve the API key from an environment variable
    if key:
        return key
    try:
        return st.secrets["AI_API_KEY"]     #This will retrieve the API key from the Streamlit secrets file
    except Exception:          # no secrets file, or no such key
        return None


st.title(":blue[Ask AI]")
st.write("Ask questions and gain insights into GitHub repository data using artificial intelligence.")
st.caption(f"Provider: {AI_PROVIDER}")

st.divider(gap="small")

api_key = find_api_key()
if not api_key:      #This will display instructions if an API key is not available
    st.info(
        "This page needs an API key.\n\n"
        "1. Get a free key at console.groq.com (or use an OpenAI key).\n"
        "2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.\n"
        "3. Paste your key in it, then restart the app."
    )
    st.stop()

conn = connect_database()

try:
    df = get_all_records(conn)      #This will retrieve all repository records from the database

except pd.errors.DatabaseError:    #This will handle errors when loading repository data
    st.info("Unable to load repository data. Run `python load_data.py` in the terminal first.")
    conn.close()
    st.stop()

conn.close()

if df.empty:     #This will check if the database contains any repository records
    st.info("The database is empty. Run `python load_data.py` first.")
    st.stop()

if "chat" not in st.session_state:    #This will initialise an empty list to store the conversation history
    st.session_state["chat"] = []

for message in st.session_state["chat"]:      #This will display previous messages from the conversation
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask a question about repository data...")     #This will collect the user's question
if question:
    with st.chat_message("user"):
        st.write(question)
    with st.spinner("Thinking..."):
        answer = ask_ai(question, df, api_key, st.session_state["chat"])      #This will send the question and repository data summary to the AI assistant
    with st.chat_message("assistant"):
        st.write(answer)      #This will display the AI-generated answer
    st.session_state["chat"] += [      #This will store the user's question and the AI-generated answer in the session state
        {"role": "user", "content": question},
        {"role": "assistant", "content": answer},
    ]

if st.session_state["chat"] and st.button("Clear Conversation"):
    st.session_state["chat"] = []         #This will clear the conversation history
    st.rerun()      #This will refresh the page
