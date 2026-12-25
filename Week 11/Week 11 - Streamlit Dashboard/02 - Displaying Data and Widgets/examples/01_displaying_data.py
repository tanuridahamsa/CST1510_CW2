"""
DISPLAYING DATA
=================
Turning a DataFrame into something someone else can actually read.
Run:  streamlit run 01_displaying_data.py
"""

import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "name": ["Firewall", "Server", "Laptop", "Printer"],
    "open_issues": [15, 5, 0, 2],
    "status": ["CRITICAL", "WARNING", "NORMAL", "WARNING"],
})

# --- 1. st.dataframe - interactive, sortable, scrollable -----------

st.dataframe(df)


# --- 2. st.table - static, simpler, no sorting ---------------------

st.table(df.head(3))


# --- 3. st.metric - a big headline number, with an optional delta -----

st.metric("Resolved security issues", 8, delta=3)


# --- 4. Status messages - colour-coded, instantly readable ---------

st.success("Security scan completed successfully")
st.warning("Suspicious activity detected")
st.error("Firewall connection failed")


# --- TRY IT ------------------------------------------------------------------
# 1. Build a small DataFrame of your own and display it with st.dataframe().
# 2. Show a metric for how many rows are flagged in your DataFrame.
# 3. Use st.success/st.warning/st.error to report your flagged count,
#    choosing the right one based on whether it is 0 or more than 0.

security_df = pd.DataFrame({
    "threat": ["Malware", "Phishing", "Ransoware", "DDoS"],
    "incidents": [8, 12, 3, 0],
    "flagged": [True, True, True, False],
})

st.dataframe(security_df)

flagged_count = security_df["flagged"].sum()

st.metric("Flagged security threats", flagged_count)

if flagged_count == 0:
    st.success("No security threats detected")

elif flagged_count == 1:
    st.warning("1 security threat detected")

else:
    st.error(f"{flagged_count} security threats detected")