"""
INPUT WIDGETS, FILTERING A DATAFRAME LIVE
=============================================
Using a widget's return value to filter what is shown - the core pattern
behind almost every dashboard.
Run:  streamlit run 02_input_widgets_and_filtering.py
"""

import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby", "Router-B"],
    "type": ["router", "switch", "access point", "router"],
    "open_issues": [12, 3, 0, 45],
})

# --- 1. A selectbox built from the data itself, not hard-coded ---------

options = ["all"] + sorted(df["type"].unique())
chosen_type = st.selectbox("Type", options)


# --- 2. Filter the DataFrame using the widget's return value ------------

if chosen_type != "all":
    filtered = df[df["type"] == chosen_type]
else:
    filtered = df

st.dataframe(filtered)
st.metric("Showing", len(filtered))


# --- 3. A slider filtering a numeric column -----------------------------

threshold = st.slider("Minimum open issues", 0, 50, 0)
above_threshold = df[df["open_issues"] >= threshold]
st.write(f"{len(above_threshold)} device(s) with {threshold}+ open issues")
if above_threshold.empty:
    st.info("No devices meet this threshold.")
else:
    st.dataframe(above_threshold, hide_index=True)


# --- 4. A checkbox toggling what's shown --------------------------------

show_only_flagged = st.checkbox("Show only devices with issues")
if show_only_flagged:
    st.dataframe(df[df["open_issues"] > 0])
else:
    st.dataframe(df)

name_query = st.text_input("Filter by device name")
name_filtered = df[df["name"].str.contains(name_query, case=False, na=False, regex=False)]
if name_filtered.empty:
    st.info("No device names match.")
else:
    st.dataframe(name_filtered, hide_index=True)


# --- 5. Same idea, three fields ---------------------------------------------
# The type selectbox above already IS the IT version. Two more domains.

survey_df = pd.DataFrame({"category": ["bug", "feature", "bug"], "score": [2, 5, 3]})
chosen_category = st.selectbox("Category", ["all"] + sorted(survey_df["category"].unique()))
category_filtered = survey_df if chosen_category == "all" else survey_df[survey_df["category"] == chosen_category]
st.metric("Average score", category_filtered["score"].mean())              # AI / Data Science

incidents_df = pd.DataFrame({"ip": ["10.0.0.5", "10.0.0.9"], "severity": ["high", "low"]})
chosen_severity = st.selectbox("Severity", ["all"] + sorted(incidents_df["severity"].unique()))
severity_filtered = incidents_df if chosen_severity == "all" else incidents_df[incidents_df["severity"] == chosen_severity]
st.dataframe(severity_filtered)                                             # Cyber Security


# --- 6. Combine two widget values in one filter -----------------------------

combined_type = st.selectbox(
    "Combined filter: device type",
    sorted(df["type"].unique()),
)
combined_minimum = st.slider(
    "Combined filter: minimum issues",
    min_value=0,
    max_value=50,
    value=0,
)
combined_filtered = df[
    (df["type"] == combined_type)
    & (df["open_issues"] >= combined_minimum)
]
st.metric("Devices matching both filters", len(combined_filtered))
st.dataframe(combined_filtered, hide_index=True)


# --- TRY IT ------------------------------------------------------------------
# 1. Add a text_input that filters df by name (partial match, case-insensitive).
# 2. Combine the type selectbox and the issues slider into one filter.
# 3. Explain, in one sentence, why the selectbox's options come from
#    df["type"].unique() rather than being typed out by hand.
