"""
main.py - Week 11: the home page. Register and log in here.

Run it: streamlit run main.py
"""
import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user

st.set_page_config(page_title="CST1510 Data App", layout="wide")
init_session()

conn = connect_database()
create_user_table(conn)

# --- NEW CODE: Automatically load data on the cloud if it's missing ---
import sqlite3
import requests
import pandas as pd

try:
    
    conn.execute("SELECT 1 FROM records LIMIT 1")
except sqlite3.OperationalError:
    
    with st.spinner("First time setup: Fetching data from the API..."):
        url = "https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&limit=500"
        try:
            response = requests.get(url, timeout=15)
            response.raise_for_status()
            data = response.json()
            
            
            df = pd.json_normalize(data["features"], sep="_")
            
            
            df = df[["properties_mag", "properties_place", "properties_time", "properties_type", "properties_status"]]
            df.columns = ["mag", "place", "time", "type", "status"]
            
            
            df.to_sql("records", conn, if_exists="replace", index=False)
            st.success("Data loaded successfully!")
        except Exception as e:
            st.error(f"Failed to fetch data: {e}")
# ----------------------------------------------------------------------

st.title("CST1510 Data App")

if st.session_state["logged_in"]:
    st.success(f"You are logged in as {st.session_state['username']}.")
    st.write("Use the menu on the left: **Data**.")
    if st.button("Log out"):
        log_out()
        st.rerun()
else:
    login_tab, register_tab = st.tabs(["Log in", "Register"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")
        if submitted:
            ok, message = login_user(conn, username, password)
            if ok:
                user = get_user(conn, username.strip())
                log_in(user[1], user[3])
                st.rerun()
            else:
                st.error(message)

    with register_tab:
        with st.form("register_form"):
            new_name = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password (8+ characters)", type="password")
            confirm = st.text_input("Confirm password", type="password")
            registered = st.form_submit_button("Register")
        if registered:
            if new_password != confirm:
                st.error("The two passwords do not match.")
            else:
                ok, message = register_user(conn, new_name, new_password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

conn.close()