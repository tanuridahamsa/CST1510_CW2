import streamlit as st
import pandas as pd
import bcrypt
import time

from app_model.users import register_user,login_user
from app_model.db import connect_database
from app_model.schema import create_user_table

st.set_page_config(page_title="Repository Monitor")

conn = connect_database()
create_user_table(conn)

st.title(":blue[Repository Monitor]")
st.divider()
st.header(":blue[Overview of Dashboard]")
st.write("This explores and analyses repository data in one place.")

st.markdown("**:blue[Repository Overview]** | *Live Data* | `Python`.")

st.subheader(":blue[Summary of monitored repositories]")
col1, col2 = st.columns(2)

col1.metric("Monitored Repositories", 10)
col2.metric("Flagged Repositories", 4)

st.markdown(":green[Low] | :blue[Medium] | :orange[High] | :red[Critical]")

st.write("Welcome to the repository monitor.")
st.write("View repository information and activity below.")

st.write("A dashboard for analysing data and identifying trends.")  
st.write("A security dashboard for monitoring suspicious activities.")       
st.write("A status page for monitoring system performance.")

st.header(":blue[Security Monitoring]")
st.write("Monitor repository activity and identify potential security risks.")
st.write("View security information through a simple dashboard.")

name = st.text_input("Enter your username")
count = st.slider("Security Threshold", 0, 100, 50)
choice = st.selectbox("Device Type", ["Firewall", "Server", "Laptop", "Printer"])

st.write(f"You selected: {choice}")
st.write(f"Security threshold is {count}")

if st.button("Start Security Scan"):
    st.write("Scanning devices...")

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Report Security Alert"):
    st.session_state.count += 1

st.write("Total security alerts:", st.session_state.count)
st.write(f"Reported by: {name}")

checked = st.checkbox("Enable Security Monitoring")
st.write("Security monitoring enabled:", checked)

if "remaining" not in st.session_state:
    st.session_state.remaining = 10

if st.button("Resolve Security Alert"):
    if st.session_state.remaining > 0:
        st.session_state.remaining -= 1

st.write("Remaining security alerts:", st.session_state.remaining)

df = pd.DataFrame({
    "name": ["Firewall", "Server", "Laptop", "Printer"],
    "type": ["security", "network", "computer", "peripheral"],
    "open_issues": [15, 5, 0, 2],
})

st.dataframe(df)
st.table(df.head(3))

st.metric("Resolved security issues", 8, delta=3)

st.success("Security scan completed successfully")
st.warning("Suspicious activity detected")
st.error("Firewall connection failed")

security_df = pd.DataFrame({
    "threat": ["Malware", "Phishing", "Ransomware", "DDoS"],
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

df = pd.DataFrame({
    "name": ["Firewall", "Server", "Laptop", "Printer"],
    "type": ["security", "network", "computer", "peripheral"],
    "open_issues": [15, 5, 0, 2],
})

options = ["all"] + sorted(df["type"].unique())
chosen_type = st.selectbox("Device Type", options)

if chosen_type != "all":
    filtered = df[df["type"] == chosen_type]
else:
    filtered = df

st.dataframe(filtered)
st.metric("Devices visible", len(filtered))

threshold = st.slider("Minimum security issues", 0, 20, 0)
above_threshold = df[df["open_issues"] >= threshold]
st.write(f"{len(above_threshold)} device(s) with {threshold}+ security issues")

show_only_flagged = st.checkbox("Show devices with security issues.")
if show_only_flagged:
    st.dataframe(df[df["open_issues"] > 0])
else:
    st.dataframe(df)

survey_df = pd.DataFrame({"category": ["accuracy", "performance", "accuracy", "performance"], "score": [4, 5, 2, 4]})
chosen_category = st.selectbox("Category", ["all"] + sorted(survey_df["category"].unique()))
category_filtered = survey_df if chosen_category == "all" else survey_df[survey_df["category"] == chosen_category]
st.metric("Average score", category_filtered["score"].mean())             

incidents_df = pd.DataFrame({"ip": ["10.0.0.10", "10.0.0.11", "10.0.0.12", "10.0.0.13"], "severity": ["critical", "high", "low", "medium"]})
chosen_severity = st.selectbox("Incident Severity", ["all"] + sorted(incidents_df["severity"].unique()))
severity_filtered = incidents_df if chosen_severity == "all" else incidents_df[incidents_df["severity"] == chosen_severity]
st.dataframe(severity_filtered)      

search_name = st.text_input("Search for a device")

name_filtered = df[df["name"].str.contains(search_name, case=False)]

st.dataframe(name_filtered)

combined_filtered = filtered[filtered["open_issues"] >= threshold]
st.dataframe(combined_filtered, hide_index=True)
st.metric("Matching Devices", len(combined_filtered))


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

if "users" not in st.session_state:
    st.session_state.users = {}     # username -> hashed password


def register(username, password):
    if username in st.session_state.users:
        return False
    st.session_state.users[username] = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    return True


def login(username, password):
    hashed = st.session_state.users.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed)

with st.form("register_form"):
    new_username = st.text_input("Create a username")
    new_password = st.text_input("Create a password", type="password")
    submitted = st.form_submit_button("Register")

if submitted:
    success, message = register_user(conn, new_username, new_password)

    if success:
        st.success(message)

    else:
        st.error(message)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    with st.form("login_form"):
        username = st.text_input("Enter your username")
        password = st.text_input("Enter your password", type="password")
        login_submitted = st.form_submit_button("Log in")

    if login_submitted:
        success, message = login_user(conn, username, password)

        if success:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.switch_page("pages/2_Dashboard.py")
        else:
            st.error(message)
else:
    st.success("Login is successful. Access has been granted.")

if st.session_state.logged_in:
    st.write("Access to security records has been granted.")                    
    st.write("Access to security incident reports has been granted.")                 
    st.write("Access to network monitoring has been granted.")


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


def require_login():
    """Stop the rest of the page from running unless logged in."""
    if not st.session_state.logged_in:
        st.warning("Access denied. Please log in to view the security dashboard")
        st.stop()

require_login()

st.title("Protected Security Dashboard")
st.write("Access granted. You can now view the security incidents reports.")

left, right = st.columns(2)
left.metric("Monitored Repositories", 10)
right.metric("Flagged Repositories", 4)

st.sidebar.title("Security Filters")
region = st.sidebar.selectbox("Threat Severity", ["Low", "Medium", "High", "Critical"])

tab1, tab2 = st.tabs(["Security Overview", "Incident Details"])
tab1.write("Summary of monitored repositories and security threats.")
tab2.write("Detailed information about detected security incidents.")

with st.expander("Advanced Security Options"):
    st.write("Additional settings for security monitoring and threat detection.")

chart_data = pd.DataFrame({"open_issues": [15, 5, 0, 2]}, index=["Firewall", "Server", "Laptop", "Printer"])
st.bar_chart(chart_data)


st.button("Run a Security Check", key="click_left")
st.button("Run a Security Check", key="click_right")

@st.cache_data
def slow_load(n):
    time.sleep(1)     # pretend this is a real, slow operation
    return pd.DataFrame({"record_id": range(n)})

df = slow_load(5)     # slow the first time this specific n is used, instant after
st.dataframe(df)

st.sidebar.selectbox("Dataset category", ["Security Records", "Incident_Logs"])                     # AI / Data Science
tab_overview, tab_by_group = st.tabs(["Security Summary", "Incident Categories"])
tab_overview.write("Summary of security records and incident logs.")

sev_tab_high, sev_tab_low = st.tabs(["High severity", "Low severity"])           
sev_tab_high.write("High-risk threats that need urgent investigation.")

@st.cache_data
def refresh_feed():
    return pd.DataFrame({"ip": ["10.0.0.10", "10.0.0.11", "10.0.0.12", "10.0.0.13"], "severity": ["critical","high", "low", "medium"]})

st.dataframe(refresh_feed())

env_col1, env_col2 = st.columns(2)                                                
env_col1.metric("Monitored Devices", 4)
env_col2.metric("Devices with Security Issues", 3)

col1, col2 = st.columns(2)
col1.metric("Total Failed Logins", 112)
col2.metric("Critical Incidents", 1)

@st.cache_data
def load_threats():
    time.sleep(2)
    return pd.DataFrame({
        "threat": ["Malware", "Phishing", "Ransomware", "DDoS"],
        "incidents": [8, 12, 3, 0]
    })

st.dataframe(load_threats())
