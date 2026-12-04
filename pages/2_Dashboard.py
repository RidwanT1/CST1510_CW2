"""
pages/2_Dashboard.py - Week 11: numbers and charts.
"""
import streamlit as st
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Dashboard")
conn = connect_database()

try:
    df = get_all_records(conn)
except Exception:
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    st.stop()

# Show some metrics
st.metric("Total Records", len(df))

# Pick a numeric column to chart
numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()

if numeric_cols:
    col_to_chart = st.selectbox("Select a column to chart", numeric_cols)
    st.bar_chart(df[col_to_chart].value_counts().head(20))
else:
    st.write("No numeric columns found to chart.")