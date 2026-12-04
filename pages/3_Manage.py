"""
pages/3_Manage.py - Week 11: add, edit and delete rows.
"""
import streamlit as st
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Manage", layout="wide")
require_login()

st.title("Manage Data")
conn = connect_database()

try:
    df = get_all_records(conn)
except Exception:
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    st.stop()

st.write("This page is for future editing. For now, you can view the raw data below.")
st.dataframe(df)

# Example of a delete button (requires a primary key, which your raw API data might not have)
# This is a placeholder to show where SQL UPDATE/DELETE would go.
if st.button("Delete last row (Demo only)"):
    st.warning("Deletion logic requires a unique ID column to be added to the database schema first.")