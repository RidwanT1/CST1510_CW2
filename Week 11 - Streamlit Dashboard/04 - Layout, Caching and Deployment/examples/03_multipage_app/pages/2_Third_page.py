"""pages/2_Third_page.py - a third page sharing the home page's state."""

import streamlit as st

st.set_page_config(page_title="Third page")
st.title("Third page")
st.write("Visits counted on the home page:", st.session_state.get("visits", 0))
