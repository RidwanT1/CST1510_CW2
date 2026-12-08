"""
pages/4_Ask_AI.py - Week 12: chat with an AI about your data.
"""
import os
import streamlit as st

from app_model.ai import ask_ai
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Ask AI", layout="wide")
require_login()

st.title("Ask AI about your data")

# 1. Load the API key (checking environment variable first, then secrets.toml)
api_key = os.environ.get("AI_API_KEY", "")
if not api_key:
    try:
        api_key = st.secrets.get("AI_API_KEY", "")
    except FileNotFoundError:
        pass

if not api_key or api_key == "paste-your-key-here":
    st.info("No AI key configured. To use this feature, add your key to `.streamlit/secrets.toml`.")
    st.stop()

# 2. Load the database records
conn = connect_database()
try:
    df = get_all_records(conn)
except Exception:
    st.error("No data found in the database. Run `python load_data.py` first.")
    st.stop()

# 3. Set up chat history in session state
if "chat" not in st.session_state:
    st.session_state["chat"] = []

# 4. Display existing chat messages
for message in st.session_state["chat"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# 5. Get user input and respond
if prompt := st.chat_input("Ask a question about the data..."):
    # Show user message
    st.session_state["chat"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = ask_ai(prompt, df, api_key=api_key, history=st.session_state["chat"][:-1])
            st.write(answer)
            
    # Save AI response to history
    st.session_state["chat"].append({"role": "assistant", "content": answer})