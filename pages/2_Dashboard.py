import streamlit as st
import pandas as pd

from app_model.db import connect_database
from app_model.records import get_all_records, Repository
from app_model.session import require_login

st.set_page_config(page_title="Security Dashboard", layout="wide")
require_login()      #This will ensure that only logged-in users can access this page

st.title(":blue[Security Dashboard]")
st.write("Explore repository statistics and analyse GitHub data through interactive charts and filters.")

conn = connect_database()

try:
    df = get_all_records(conn)     #This will retrieve all repository records from the database

except pd.errors.DatabaseError:    #This will handle errors when loading repository data
    st.info("Unable to load repository data. Run `python load_data.py` in the terminal first.")
    conn.close()
    st.stop()

conn.close()

if df.empty:      #This will check if the database contains any repository records
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

#This will replace the missing programming languages with Unknown
df["language"] = df["language"].fillna("Unknown")

#Choose what to look at
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

category = st.sidebar.selectbox("Group by (text column)", text_columns, index=text_columns.index("language"))
value = st.sidebar.selectbox("Measure (number column)", number_columns, index=number_columns.index("open_issues"))

#Filter records
choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value])     #This will filter the records based on the selected categories and remove missing measurement values

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

#Headline numbers
st.subheader(":blue[Repository Statistics]")

c1, c2, c3 = st.columns(3)
c1.metric("Total Repositories", len(df), border=True)
c2.metric(f"Average {value.replace('_', ' ').title()}", round(df[value].mean(), 2), border=True)      #This will calculate and display the average value
c3.metric(f"Highest {value.replace('_', ' ').title()}", df[value].max(), border=True)     #This will display the highest value

st.divider(gap="small")

#Charts
left, right = st.columns(2)

left.subheader(f":blue[Repositories per {category.replace('_', ' ').title()}]")
left.bar_chart(df[category].value_counts(), color="#FDBA74")     #This will display the number of repositories in each category

right.subheader(f":blue[Average {value.replace('_',' ').title()} per {category.replace('_',' ').title()}]")
right.bar_chart(df.groupby(category)[value].mean(), color="#A78BFA")      #This will calculate and display the average value for each category

st.divider(gap="small")

st.subheader(f":blue[{value.replace('_', ' ').title()} per Repository]")
st.line_chart(df[value].reset_index(drop=True), color="#F472B6")      #This will display the selected numerical value across the repositories

st.divider(gap="small")

#Display the repository with the highest number of open issues
st.subheader(":blue[Repository with the Most Open Issues]")

if df["open_issues"].notna().any():
    highest_issues = df.loc[df["open_issues"].idxmax()]        #This will identify the repository with the highest number of open issues

    repository = Repository(
        highest_issues["name"],
        highest_issues["language"],
        highest_issues["stars"],
        highest_issues["forks"],
        highest_issues["open_issues"]
    )

    st.metric(repository.name, repository.get_open_issues(), border=True)
    st.write(f"Open Issues Status: {repository.issues_status()}")       #This will display the repository's open issues category

else:
    st.info("No open issues data is available.")