import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user, User
from pathlib import Path
from app_model.records import load_csv

st.set_page_config(page_title="Repository Security Monitor", layout="wide")   #This will arrange the appearance of the Home page
init_session()

conn = connect_database()    #This will set up a database connection and create the users table
create_user_table(conn)

cur = conn.cursor()     #This will check if the records table exists in the database
cur.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'records'")

if cur.fetchone() is None:    #This will load the repository data if the records table does not exist
    csv_file = Path(__file__).parent / "DATA" / "raw.csv"

    if csv_file.exists():
        load_csv(conn, csv_file)

st.title(":blue[Repository Security Monitor]")

if st.session_state["logged_in"]:      #This will check if the user is logged in
    st.subheader("Welcome to the Repository Security Monitor")

    st.write("This application allows users to monitor and analyse GitHub repository data, explore repository statistics and manage security records through an interactive dashboard.")

    st.success(f"You are logged in as {st.session_state['username']}.")

    st.divider()
    
    st.header(":blue[Explore the Application]")

    col1, col2 = st.columns(2)    #This will create two columns to display the application's features

    with col1:
        with st.container(border=True):
            st.subheader(":blue[Security Data]")
            st.write("View, search, filter and sort repository records.")

        with st.container(border=True):
            st.subheader(":blue[Manage Security Records]")
            st.write("Add, update and delete repository records.")

    with col2:
        with st.container(border=True):
            st.subheader(":blue[Security Dashboard]")
            st.write("Analyse repository statistics through interactive charts.")  

        with st.container(border=True):
            st.subheader(":blue[Ask AI]")
            st.write("Ask questions and gain insights from repository data.")

    st.info("Use the navigation menu on the left to access the application's features.")

    st.divider()

    if st.button("Log out"):     #This will log users out and refresh the page
        log_out()
        conn.close()
        st.rerun()

else:      #This shows the login and registration tabs for users who are not logged in yet
    login_tab, register_tab = st.tabs(["Log in", "Register"])

    with login_tab:     #This will collect the user's login details
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")

        if submitted:     #This will check if the entered login details are correct
            ok, message = login_user(conn, username, password)

            if ok:      #This will create a User object by using the account information
                user = User(*get_user(conn, username.strip()))
                log_in(user.username, user.role)     #This will store the user's login information in the session state
                conn.close()
                st.rerun()

            else:
                st.error(message)

    with register_tab:    #This will collect the required information for account registration
        with st.form("register_form"):
            new_name = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password (8+ characters)", type="password")
            confirm = st.text_input("Confirm password", type="password")
            registered = st.form_submit_button("Register")

        if registered:     #This will check if both the entered passwords match
            if new_password != confirm:
                st.error("The two passwords do not match.")

            else:    #This will validate the registration details and create a new account 
                ok, message = register_user(conn, new_name, new_password)

                if ok:
                    st.success(message)

                else:
                    st.error(message)

conn.close()   #This will close the database connection