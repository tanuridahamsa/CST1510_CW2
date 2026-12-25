"""
pages/1_Second_page.py - a second page. It can read what the home page stored in session_state.
"""

import streamlit as st

st.set_page_config(page_title="Security Dashboard")

if not st.session_state.get("logged_in", False):
    st.warning("Acccess denied. Please log in on the home page.")
    st.stop()

st.title("Security Dashboard")
st.success("Login is successful. Access has been granted.")

st.write("Access to security records has been granted.")
st.write("Access to security incident reports has been granted.")
st.write("Access to network monitoring has been granted.")


# --- TRY IT ------------------------------------------------------------------
# 1. Add a third page called 2_Third_page.py and look at the menu.
# 2. Make this page call st.stop() unless st.session_state["visits"] is above 0.
