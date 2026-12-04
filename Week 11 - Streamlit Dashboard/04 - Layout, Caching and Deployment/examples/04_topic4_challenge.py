"""A CACHED, FILTERABLE DEVICE DASHBOARD
=========================================
Run: streamlit run 04_topic4_challenge.py
"""

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Device Overview", layout="wide")
st.title("Device Overview")


@st.cache_data
def load_devices():
    return pd.DataFrame({
        "name": ["Router-A", "Switch-1", "AP-Lobby", "Router-B"],
        "type": ["router", "switch", "access point", "router"],
        "open_issues": [12, 3, 0, 45],
    })


df = load_devices()
device_types = ["all"] + sorted(df["type"].unique())
chosen_type = st.sidebar.selectbox("Device type", device_types)
filtered = df if chosen_type == "all" else df[df["type"] == chosen_type]

left, right = st.columns(2)
left.metric("Devices shown", len(filtered))
right.metric("Open issues", int(filtered["open_issues"].sum()))
st.dataframe(filtered, hide_index=True)
