"""
MORE WIDGETS AND CHARTS
===========================
st.multiselect lets the user pick several options, st.number_input takes a number,
and st.line_chart draws a line. The three together make a small filter-and-chart page.
Run:  streamlit run 03_more_widgets_and_charts.py
"""

import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=8),
    "ip": ["10.0.0.10", "10.0.0.11", "10.0.0.12", "10.0.0.13"] * 2,
    "failed_logins": [12, 9, 15, 11, 18, 14, 20, 13],
})

st.title("Security Incidents")

# Build the options from the data itself, and start with everything selected
ips = sorted(df["ip"].unique())
chosen = st.multiselect("IP Addresses", ips, default=ips)
minimum = st.number_input("Minimum Failed Logins", min_value=0, value=0, step=1)

filtered = df[df["ip"].isin(chosen) & (df["failed_logins"] >= minimum)]
st.metric("Rows shown", len(filtered))

if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.line_chart(filtered.set_index("day")["failed_logins"])
    st.dataframe(filtered, hide_index=True)

    total_failed_logins = filtered.groupby("ip")["failed_logins"].sum()
    st.bar_chart(total_failed_logins)


# --- TRY IT ------------------------------------------------------------------
# 1. Add a st.bar_chart of the total sales per city (use groupby).
# 2. Choose no cities at all and check that the warning appears.
