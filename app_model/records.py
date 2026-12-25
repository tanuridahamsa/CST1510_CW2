"""
records.py - Week 10: your API data, stored in the 'records' table.

The table is created from raw.csv, so its columns are whatever your data has.
Each row can be found by its row_id (SQLite's built-in rowid).
"""

import pandas as pd

TABLE = "records"

class Repository:     #This class represents an individual GitHub repository
    def __init__(self, name, language, stars, forks, open_issues):
        self.name = name      #This will initialise the attributes of the repository
        self.language = language
        self.stars = stars
        self.forks = forks
        self.open_issues = open_issues

    def get_open_issues(self):      #This will return the number of open issues
        return self.open_issues

    def issues_status(self):    #This will categorise repositories based on their number of open issues
        if self.open_issues >= 100:
            return "High"

        elif self.open_issues >= 50:
            return "Moderate"

        else:
            return "Low"

    def is_valid(self):     #This will validate the repository information
        if self.name.strip() == "" or self.language.strip() == "":
            return False    #This will reject empty repository names or languages

        elif self.stars < 0 or self.forks < 0 or self.open_issues < 0:
            return False    #This will reject negative numerical values

        else:
            return True


def load_csv(conn, csv_path):
    """Copy a CSV file into the records table (replacing what was there). Returns the number of rows."""
    df = pd.read_csv(csv_path)      #This will read the CSV file into a DataFrame
    df.to_sql(TABLE, conn, if_exists="replace", index=False)    #This will store the data in the SQLite database
    return len(df)


def get_columns(conn):
    """The column names of the records table."""
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM {TABLE} LIMIT 0")
    return [column[0] for column in cur.description]


def get_all_records(conn):
    """Every row, as a table, with a row_id column at the front."""
    return pd.read_sql(f"SELECT rowid AS row_id, * FROM {TABLE}", conn)


def count_records(conn):    #This will return the total number of repository records
    cur = conn.cursor()
    cur.execute(f"SELECT COUNT(*) FROM {TABLE}")
    return cur.fetchone()[0]


def _check_column(conn, column):
    """A ? can protect a value but not a column NAME, so names are checked against the real list."""
    if column not in get_columns(conn):
        raise ValueError(f"Unknown column: {column}")


def search_records(conn, column, text):
    """Rows where a column contains some text."""
    _check_column(conn, column)
    sql = f"SELECT rowid AS row_id, * FROM {TABLE} WHERE {column} LIKE ?"
    return pd.read_sql(sql, conn, params=(f"%{text}%",))


def add_record(conn, values):
    """INSERT one row. 'values' is a dictionary {column: value}."""
    for column in values:
        _check_column(conn, column)
    names = ", ".join(values)
    marks = ", ".join("?" for _ in values)    #This will create placeholders for the values
    cur = conn.cursor()
    cur.execute(f"INSERT INTO {TABLE} ({names}) VALUES ({marks})", tuple(values.values()))
    conn.commit()     #This will save the changes to the database


def update_record(conn, row_id, column, value):
    """UPDATE one value in one row. Returns how many rows changed (0 if the row_id does not exist)."""
    _check_column(conn, column)
    cur = conn.cursor()
    cur.execute(f"UPDATE {TABLE} SET {column} = ? WHERE rowid = ?", (value, row_id))    #This will update a specific repository record by using its row ID
    conn.commit()
    return cur.rowcount


def delete_record(conn, row_id):
    """DELETE one row. Returns how many rows were deleted."""
    cur = conn.cursor()
    cur.execute(f"DELETE FROM {TABLE} WHERE rowid = ?", (row_id,))    #This will delete a specific repository record by using its row ID
    conn.commit()
    return cur.rowcount
