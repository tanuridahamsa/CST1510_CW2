import streamlit as st
import pandas as pd

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Security Data", layout="wide")
require_login()    #This will ensure that only logged-in users can access this page

st.title(":blue[Security Data]")
st.write("Explore GitHub repository records using interactive search, filtering and sorting features.")

conn = connect_database()

try:
    df = get_all_records(conn)     #This will retrieve all repository records from the database
except pd.errors.DatabaseError:       #This will handle errors when loading repository data
    st.info("Unable to load repository data. Check the database or run `python load_data.py`.")
    conn.close()
    st.stop()

st.header(":blue[Repository Overview]")

col1, col2, col3 = st.columns(3)

col1.metric("Total Repositories", len(df))      #This will display the total number of repositories, open issues and stars
col2.metric("Total Open Issues", int(df["open_issues"].sum()))
col3.metric("Total Stars", int(df["stars"].sum()))

st.divider(gap="small")

st.header(":blue[Search and Filter Records]")

# Search records
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Search Value", placeholder="Enter a search value")

if search_text:     #This will retrieve records that match the user's search value
    df = search_records(conn, search_column, search_text)

#This will replace the missing programming languages with Unknown
df["language"] = df["language"].fillna("Unknown")

#Filter repositories based on the number of open issues
if not df.empty:
    max_issues = int(df["open_issues"].max())

    if max_issues > 0:
        selected_max = st.slider(
            "Maximum Open Issues",
            0,
            max_issues,
            max_issues
        )

        df = df[df["open_issues"] <= selected_max]      #This will display repositories within the selected maximum number of open issues

#Sort records
sort_column = st.selectbox("Sort by", df.columns)
descending = st.checkbox("Descending", value=True)
df = df.sort_values(sort_column, ascending=not descending)     #This will sort the records in ascending or descending order

st.divider(gap="small")

st.header(":blue[Repository Records]")

st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True)      #This will display the selected repository records as an interactive table

#This will allow the users to download the repository records in a CSV file
st.download_button(
    label="Download CSV",
    data=df.to_csv(index=False),
    file_name="repository_records.csv",
)
conn.close()     #This will close the database connection