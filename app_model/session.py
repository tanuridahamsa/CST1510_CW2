"""
session.py - Week 11: remember who is logged in. (st.session_state survives page reruns.)
"""

import streamlit as st

def init_session():
    """Make sure the three login values exist."""
    if "logged_in" not in st.session_state:    #This will initialise the default session state values
        st.session_state["logged_in"] = False
        st.session_state["username"] = ""
        st.session_state["role"] = ""


def log_in(username, role):      #This will store the user's login details in the session state
    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.session_state["role"] = role


def log_out():      #This will reset the user's login status and account information
    st.session_state["logged_in"] = False
    st.session_state["username"] = ""
    st.session_state["role"] = ""
    st.session_state["chat"] = []      #This will clear the user's AI chat history


def require_login():
    """Put this at the top of every page that needs a login. Logged out? The page stops here."""
    init_session()
    if not st.session_state["logged_in"]:     #This will prevent unauthorised users from accessing protected pages
        st.warning("Access denied. Please log in through the Home page to continue.")
        st.stop()     #This will stop further execution of the page
    st.sidebar.write(f"Logged in as **{st.session_state['username']}**")

    if st.sidebar.button("Logout"):
        log_out()
        st.switch_page("Home.py")      #This will redirect the user to the Home page after logging out