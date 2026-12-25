"""
YOUR FIRST APP
================
Not a script you run with `python` - a page you run with `streamlit run`.
Run:  streamlit run 01_your_first_app.py
"""

import streamlit as st

# --- 1. st.title, st.header, st.write - the basics ------------------

st.title("Repository Monitor")
st.header("Overview of Dashboard")
st.write("This explores and analyses repository data in one place.")


# --- 2. Markdown works too ------------------------------------------

st.markdown("**Repository Overview**, *Live Data*, and `Python`.")


# --- 3. st.write is the swiss-army display tool ----------------------
# It handles text, numbers, dicts, lists - almost anything - without you
# needing to pick a specific function.

st.write("Summary of monitored repositories")
st.write({"repos": 10, "flagged": 4})
st.write([10, 20, 30])


# --- 4. Every st.something() call draws one element, top to bottom -------
# Your script runs like a normal Python file, start to finish - each line
# that calls streamlit adds one more thing to the page, in order.

st.write("Welcome to the repository monitor.")
st.write("View repository information and activity below.")


# --- 5. Same idea, three fields ---------------------------------------------
# Same st.write() page, three audiences who never need to run any Python.

st.write("A dashboard someone can open without running any Python themselves.")  # AI / Data Science
st.write("An incident console a non-technical colleague can actually use.")       # Cyber Security
st.write("A status page anyone on the team can check, not just you.")             # IT


# --- TRY IT ------------------------------------------------------------------
# 1. Run this file with `streamlit run 01_your_first_app.py` and watch it
#    open in your browser.
# 2. Add your own st.title() and two st.write() calls below the existing ones.
# 3. Change some text and save the file - Streamlit offers to rerun. Try it.

st.title("Security Monitoring")
st.write("Monitor repository activity and identify potential security risks.")
st.write("View security information through a simple dashboard.")