import pandas as pd

from app_model.ai import ask_ai, build_data_summary
from app_model.db import connect_database
from app_model.records import add_record, count_records, delete_record, get_all_records, search_records, update_record, Repository
from app_model.schema import create_user_table
from app_model.users import get_user, login_user, register_user, User, generate_hash


def make_db(tmp_path):
    """A fresh, empty database in a temporary folder for each test."""
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    return conn


def make_records(tmp_path):    #This will create sample records in a temporary database for testing
    conn = make_db(tmp_path)
    pd.DataFrame({"name": ["a", "b"], "score": [1.0, 2.0]}).to_sql("records", conn, index=False)
    return conn


# ---- users ---------------------------------------------------------------------

def test_register_then_login(tmp_path):      #This will test successful user registration and login
    conn = make_db(tmp_path)
    assert register_user(conn, "anna", "longenough1")[0] is True
    assert login_user(conn, "anna", "longenough1")[0] is True


def test_wrong_password_is_refused(tmp_path):     #This will check if an incorrect password is rejected
    conn = make_db(tmp_path)
    register_user(conn, "anna", "longenough1")
    assert login_user(conn, "anna", "not-the-password")[0] is False


def test_duplicate_username_is_refused(tmp_path):     #This will check if duplicate usernames are rejected regardless of capitalisation
    conn = make_db(tmp_path)
    register_user(conn, "anna", "longenough1")
    assert register_user(conn, "ANNA", "longenough1")[0] is False


def test_password_is_not_stored_as_plain_text(tmp_path):     #This will check that the original password is not stored as plain text
    conn = make_db(tmp_path)
    register_user(conn, "anna", "longenough1")
    assert "longenough1" not in get_user(conn, "anna")[2]


# ---- data ----------------------------------------------------------------------

def test_add_update_delete(tmp_path):    #This will test whether records can be added, updated and deleted successfully
    conn = make_records(tmp_path)
    add_record(conn, {"name": "c", "score": 3.0})
    assert count_records(conn) == 3
    update_record(conn, 1, "score", 9.0)
    assert get_all_records(conn).iloc[0]["score"] == 9.0
    delete_record(conn, 1)
    assert count_records(conn) == 2


def test_search_finds_a_known_row(tmp_path):     #This will check whether the search function retrieves the expected record
    conn = make_records(tmp_path)
    assert len(search_records(conn, "name", "a")) == 1


def test_unknown_column_is_blocked(tmp_path):     #This will check whether an invalid column name containing an SQL injection attempt is rejected
    conn = make_records(tmp_path)
    try:
        search_records(conn, "score; DROP TABLE records", "x")
        assert False, "should have raised an error"
    except ValueError:
        pass


# ---- AI (no network: a fake client stands in) -----------------------------------

class FakeClient:
    """Pretends to be the AI client and remembers what it was sent."""

    def __init__(self):
        self.sent = None
        self.chat = self
        self.completions = self

    def create(self, **kwargs):       #This will generate a simulated AI response without making a real API request
        self.sent = kwargs["messages"]
        message = type("Message", (), {"content": "fake answer"})()
        choice = type("Choice", (), {"message": message})()
        return type("Response", (), {"choices": [choice]})()


def test_summary_mentions_rows_and_columns():      #This will check whether the dataset summary contains the correct row count and column name
    text = build_data_summary(pd.DataFrame({"x": [1, 2, 3]}))
    assert "3 rows" in text and "x" in text


def test_summary_counts_the_categories():     #This will check whether the category counts are calculated correctly
    text = build_data_summary(pd.DataFrame({"kind": ["cat", "cat", "dog"]}))
    assert "cat: 2" in text and "dog: 1" in text


def test_ask_ai_sends_the_question_and_returns_the_answer():     #This will check whether the question is sent correctly and the expected answer is returned
    client = FakeClient()
    answer = ask_ai("How many rows?", pd.DataFrame({"x": [1, 2]}), client=client)
    assert answer == "fake answer"
    assert client.sent[-1] == {"role": "user", "content": "How many rows?"}


def test_ask_ai_without_a_key_does_not_crash():   #This will check whether a missing API key is handled without crashing
    assert "No API key" in ask_ai("hi", pd.DataFrame({"x": [1]}))

def test_summary_counts_languages():   #This will check whether the programming languages are counted correctly
    data = pd.DataFrame({"language": ["Python", "Python", "Java"]})
    text = build_data_summary(data)
    assert "Python: 2" in text and "Java: 1" in text

# ---- Repository class ------------------------------------------------------------

def test_repository_open_issues():     #This will check whether the correct number of open issues is returned
    repository = Repository("test", "Python", 100, 20, 700)
    assert repository.get_open_issues() == 700


def test_high_issues_status():    #This will test the High category, including its boundary value of 100
    repository = Repository("test", "Python", 100, 20, 700)
    assert repository.issues_status() == "High"

    repository = Repository("test", "Python", 100, 20, 100)
    assert repository.issues_status() == "High"


def test_moderate_issues_status():   #This will test the lower and upper boundary values of the Moderate category
    repository = Repository("test", "Python", 100, 20, 99)
    assert repository.issues_status() == "Moderate"

    repository = Repository("test", "Python", 100, 20, 50)
    assert repository.issues_status() == "Moderate"


def test_low_issues_status():     #This will test the Low category using 49 and 0 open issues
    repository = Repository("test", "Python", 100, 20, 49)
    assert repository.issues_status() == "Low"

    repository = Repository("test", "Python", 100, 20, 0)
    assert repository.issues_status() == "Low"

def test_valid_repository():    #This will check whether valid repository information is accepted
    repository = Repository("test", "Python", 100, 20, 5)
    assert repository.is_valid() is True


def test_empty_repository_details():   #This will check whether empty repository names and languages are rejected
    repository = Repository("", "Python", 100, 20, 5)
    assert repository.is_valid() is False

    repository = Repository("test", "", 100, 20, 5)
    assert repository.is_valid() is False


def test_negative_repository_values():    #This will check whether negative values for stars, forks and open issues are rejected
    repository = Repository("test", "Python", -1, 20, 5)
    assert repository.is_valid() is False

    repository = Repository("test", "Python", 100, -1, 5)
    assert repository.is_valid() is False

    repository = Repository("test", "Python", 100, 20, -1)
    assert repository.is_valid() is False

# ---- User class ----------------------------------------------------------------

def test_user_details():    #This will check whether the User object stores the correct account information
    user = User(1, "anna", "test_hash", "user")

    assert user.user_id == 1
    assert user.username == "anna"
    assert user.password_hash == "test_hash"
    assert user.role == "user"

def test_user_correct_password():     #This will check whether the correct password is accepted
    password_hash = generate_hash("longenough1")
    user = User(1, "anna", password_hash, "user")

    assert user.verify_password("longenough1") is True

def test_user_incorrect_password():   #This will check whether an incorrect password is rejected
    password_hash = generate_hash("longenough1")
    user = User(1, "anna", password_hash, "user")

    assert user.verify_password("wrongpassword") is False
