"""REGISTER, LOG IN, AND PROTECT A PAGE
=========================================
Run: streamlit run 03_topic3_challenge.py
"""

import bcrypt
import streamlit as st

st.title("Protected Area Challenge")

if "challenge_users" not in st.session_state:
    st.session_state["challenge_users"] = {}
if "challenge_logged_in" not in st.session_state:
    st.session_state["challenge_logged_in"] = False

users = st.session_state["challenge_users"]

if st.session_state["challenge_logged_in"]:
    st.success(f"Welcome, {st.session_state['challenge_username']}.")
    st.write("Protected message: you are now signed in.")
    if st.button("Log out", key="challenge_logout"):
        st.session_state["challenge_logged_in"] = False
        st.session_state.pop("challenge_username", None)
        st.rerun()
    st.stop()

st.subheader("Register")
with st.form("challenge_register_form"):
    new_username = st.text_input("Choose a username")
    new_password = st.text_input("Choose a password (8+ characters)", type="password")
    register_submitted = st.form_submit_button("Register")

if register_submitted:
    new_username = new_username.strip()
    if not new_username:
        st.error("Username cannot be empty.")
    elif len(new_password) < 8:
        st.error("Password must be at least 8 characters.")
    elif new_username in users:
        st.error("That username is already taken.")
    else:
        users[new_username] = bcrypt.hashpw(
            new_password.encode("utf-8"), bcrypt.gensalt()
        )
        st.success("Registered. You can log in now.")

st.subheader("Log in")
with st.form("challenge_login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    login_submitted = st.form_submit_button("Log in")

if login_submitted:
    hashed = users.get(username.strip())
    if hashed is not None and bcrypt.checkpw(password.encode("utf-8"), hashed):
        st.session_state["challenge_logged_in"] = True
        st.session_state["challenge_username"] = username.strip()
        st.rerun()
    else:
        st.error("Wrong username or password.")
