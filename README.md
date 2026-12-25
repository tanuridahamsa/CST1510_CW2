# CST1510 Coursework 2

## Project Description
The Repository Security Monitor is designed to observe and analyse GitHub repository data, such as open issues and repository statistics. It is intended for users who want to monitor the repository data by using an interactive dashboard.

This application includes user registration and login, searching, filtering, sorting, data visualisation, record management and an AI assistant.

**Data:** GitHub REST API (https://api.github.com/orgs/rapid7/repos)

## Running the Application 

This will install the required libraries:

```
pip install -r requirements.txt
```

Retrieve the data from the GitHub API: 

```
python fetch_data.py
```

Load the data into the database:

```
python load_data.py
```

**Note:** If you run `python load_data.py` again, the existing repository records are going to be replaced with the data from the CSV file. Any other changes which are made to the repository records will also be lost, but the registered accounts will be unchanged.

Run the Streamlit application:

```
streamlit run Home.py
```
Register an account and log in to get access to the application's features through the navigation menu.

## Ask AI
To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` if it does not already exist and add your API key. 

The `secrets.toml` file should never be uploaded to GitHub. The remaining features of the application can be used without needing an AI API key.

## Project Files

| File | Job |
|---|---|
| `fetch_data.py` | Retrieves data from the GitHub API |
| `load_data.py` | Loads the data into the database |
| `Home.py`, `pages/` | Contains the Streamlit application |
| `app_model/` | Handles the database, users, records, login state and AI |
| `DATA/` | Stores the repository data and local database |
| `tests/` | Contains automated tests for the application |
| `.streamlit/config.toml` | Configures the appearance of the application |
| `requirements.txt` | Lists the required Python libraries |
| `.gitignore` | Prevents untracked private and unnecessary files from being added to Git |

## Running the Tests

This will run the automated tests without requiring an internet connection or an API key:

```
python -m pytest tests/test_project.py -v

```