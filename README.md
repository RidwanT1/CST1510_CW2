# CST1510 CW2 - Data Dashboard Web App

A full-stack Python web application that fetches external data, securely authenticates users, stores data in a SQLite database, and provides interactive dashboards and an AI assistant using Streamlit.

## Features
* **Data Pipeline:** Fetches live data from an external API, cleans it using `pandas`, and saves it to a local SQLite database.
* **Secure Authentication:** User registration and login using `bcrypt` password hashing and salting (no plaintext passwords are ever stored).
* **Interactive Dashboard:** A multi-page Streamlit app with protected routes (users must be logged in to view data).
* **Data Management:** Search, filter, and view data records.
* **AI Assistant:** A chat interface powered by the OpenAI/Groq API that answers questions based on a summary of your dataset.

## Project Structure
```text
CST1510_CW2/
│
├── app_model/               # Core logic package
│   ├── ai.py                # AI integration and prompt building
│   ├── db.py                # Database connection logic
│   ├── records.py           # Data handling and SQL queries for records
│   ├── schema.py            # SQL table creation
│   ├── session.py           # Streamlit session state (login memory)
│   └── users.py             # User registration, login, and hashing
│
├── pages/                   # Streamlit multi-page app
│   ├── 1_Data.py            # View and search data
│   ├── 2_Dashboard.py       # Data visualizations
│   ├── 3_Manage.py          # Data management interface
│   └── 4_Ask_AI.py          # AI chat page
│
├── tests/                   # Automated tests
│   └── test_project.py      # Pytest suite for database, auth, and AI
│
├── DATA/                    # Local data storage (ignored by Git)
│   ├── app.db               # SQLite database
│   └── raw.csv              # Fetched API data
│
├── main.py                  # Entry point (Home/Login page)
├── fetch_data.py            # Script to fetch API data
├── load_data.py             # Script to load CSV/text into the database
├── requirements.txt         # Required Python libraries
├── pytest.ini               # Pytest configuration
└── README.md                # Project documentation