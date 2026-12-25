import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, get_columns, update_record, Repository
from app_model.session import require_login

st.set_page_config(page_title="Manage Records", layout="wide")

require_login()     #This will ensure that only logged-in users can access this page

st.title(":blue[Manage Security Records]")
st.write("Manage GitHub repository records by adding, updating and deleting existing data.")

conn = connect_database()

try:
    df = get_all_records(conn)     #This will retrieve all repository records from the database

except pd.errors.DatabaseError:     #This will handle errors when loading repository data
    st.info("Unable to load repository data. Run `python load_data.py` in the terminal first.")
    conn.close()
    st.stop()

if df.empty:    #This will check if the database contains any repository records
    st.info("The database is empty. Run 'python load_data.py' in the terminal first.")
    conn.close()
    st.stop()

st.subheader(":blue[Current Security Records]")
if "success_message" in st.session_state:     #This will display the success message after the page reruns
    st.success(st.session_state["success_message"])
    del st.session_state["success_message"]

st.metric("Total Records", len(df), border=True)
st.dataframe(df, hide_index=True)

st.divider(gap="small")

# Identify numerical and text columns
columns = get_columns(conn)
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

#This will create separate tabs for adding, updating and deleting records
add_tab, edit_tab, delete_tab = st.tabs(["Add Record", "Update Record", "Delete Record"])

with add_tab:
    st.subheader(":blue[Add a New Record]")

    with st.form("add_form"):
        values = {}

        for column in columns:      #This will create suitable input fields based on the column's data type
            if is_number[column]:
                values[column] = st.number_input(column.replace("_", " ").title(), min_value=0, value=0, step=1)
            else:
                values[column] = st.text_input(column.replace("_", " ").title())

        if st.form_submit_button("Add Record"):

            repository = Repository(     #This will create a Repository object using the entered information
                values["name"],
                values["language"],
                values["stars"],
                values["forks"],
                values["open_issues"]
            )

            if any(str(value).strip() == "" for value in values.values()):    #This will check if any required fields are empty
                st.warning("Please complete all fields.")

            elif not repository.is_valid():                #This will validate the entered repository information
                st.warning("Please enter valid repository details.")

            else:
                try:
                    add_record(conn, values)       #This will add the new repository record to the database
                    st.session_state["success_message"] = "Record added successfully."
                    conn.close()
                    st.rerun()      #This will refresh the page to display the newly added record

                except Exception as e:       #This will handle errors when adding a record
                    st.error(f"Failed to add the record: {e}")

with edit_tab:
    st.subheader(":blue[Update an Existing Record]")

    row_id = st.number_input("Record ID (shown on the Data page)", min_value=1, step=1, key="edit_id")     #This will allow users to select the record ID and column they want to update
    column = st.selectbox("Select Column", columns, format_func=lambda c: c.replace("_", " ").title(), key="edit_col")

    if is_number[column]:    #This will display the appropriate input field based on the selected column
        new_value = st.number_input("Enter New Value", min_value=0, value=0, step=1, key="edit_number")
    else:
        new_value = st.text_input("Enter New Value", key="edit_text")

    if st.button("Update Record"):
        if str(new_value).strip() == "":
            st.warning("Please enter a new value.")

        else:
            try:
                selected = df[df["row_id"] == int(row_id)]     #This will identify the repository record using its row ID

                if selected.empty:
                    st.error("Record not found.")

                else:
                    details = selected.iloc[0].to_dict()
                    details[column] = new_value        #This will replace the selected value before validation

                    repository = Repository(
                        details["name"],
                        details["language"] if pd.notna(details["language"]) else "Unknown",
                        details["stars"],
                        details["forks"],
                        details["open_issues"]
                    )

                    if not repository.is_valid():     #This will validate the updated repository information
                        st.warning("Please enter valid repository details.")

                    elif update_record(conn, int(row_id), column, new_value):    #This will update the selected record in the database
                        st.session_state["success_message"] = "Record updated successfully."
                        conn.close()
                        st.rerun()

                    else:
                        st.error("Record not found.")

            except Exception as e:      #This will handle errors when updating a record
                st.error(f"Failed to update the record: {e}")

with delete_tab:
    st.subheader(":blue[Delete an Existing Record]")

    delete_id = st.number_input("Record ID to Delete", min_value=1, step=1, key="delete_id")
    confirm = st.checkbox("Confirm deletion")

    if st.button("Delete Record", disabled=not confirm):     #This will prevent users from deleting a record without confirming
        try:
            if delete_record(conn, int(delete_id)):     #This will delete the selected record using its row ID
                st.session_state["success_message"] = "Record deleted successfully."
                conn.close()
                st.rerun()

            else:
                st.error("Record not found.")

        except Exception as e:       #This will handle errors when deleting a record
            st.error(f"Failed to delete the record: {e}")

conn.close()    #This will close the database connection