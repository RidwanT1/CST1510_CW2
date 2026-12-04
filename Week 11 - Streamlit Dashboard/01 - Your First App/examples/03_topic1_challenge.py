import streamlit as st

st.title("Rerun Counter")

if "challenge_count" not in st.session_state:
    st.session_state.challenge_count = 0

name = st.text_input("Your name", key="challenge_name")

if st.button("Add one"):
    st.session_state.challenge_count += 1

st.write(f"Current name: {name}")
st.write("Count:", st.session_state.challenge_count)
