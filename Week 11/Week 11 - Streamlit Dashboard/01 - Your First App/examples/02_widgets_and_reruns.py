"""
WIDGETS AND THE RERUN MODEL
==============================
The single most important idea in Streamlit: every interaction reruns your
WHOLE script, top to bottom.
Run:  streamlit run 02_widgets_and_reruns.py
"""

import streamlit as st

# --- 1. Widgets return their current value ---------------------------

name = st.text_input("Enter your username")
count = st.slider("Security Threshold", 0, 100, 50)
choice = st.selectbox("Device Type", ["router", "switch", "access point"])

st.write(f"You selected: {choice}")
st.write(f"Security threshold is {count}")


# --- 2. Moving a widget reruns the ENTIRE script from the top -----------
# Not just this line - every line above, again, from st.title() down.
# This keeps the mental model simple: no callbacks, no event handlers.

if st.button("Start Security Scan"):
    st.write("Scanning devices...")


# --- 3. The catch: ordinary variables reset on every rerun -----------

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Report Security Alert"):
    st.session_state.count += 1

st.write("Total security alerts:", st.session_state.count)

# Without session_state, "Total clicks" would go back to 0 every single
# rerun - a plain variable does not survive the script running again.


# --- TRY IT ------------------------------------------------------------------
# 1. Add a checkbox and print whether it is checked.
# 2. Add your own st.session_state counter that decreases instead of increases.
# 3. Explain, in one sentence, why a plain Python variable cannot be used to
#    count clicks across reruns, but st.session_state can.

checked = st.checkbox("Enable Security Monitoring")
st.write("Security monitoring enabled:", checked)

if "remaining" not in st.session_state:
    st.session_state.remaining = 10

if st.button("Resolve Security Alert"):
    st.session_state.remaining -= 1

st.write("Remaining security alerts:", st.session_state.remaining)

# A normal python variable will resets every time script returns, while st.session_state will store its value across reruns.