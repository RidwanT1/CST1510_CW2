"""
load_data.py - Week 10: copy users.txt and raw.csv into DATA/app.db.
"""

import csv
from pathlib import Path

import pandas as pd

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.users import add_user
from app_model.records import save_records

PROJECT = Path(__file__).parent
RAW_CSV = PROJECT / "DATA" / "raw.csv"
USERS_TXT = PROJECT / "DATA" / "users.txt"


def load_users(conn):
    """Read users.txt (username,hash) and insert into the database."""
    if not USERS_TXT.exists():
        print(f"Skipping users: {USERS_TXT.name} not found.")
        return

    print("Loading users...")
    with open(USERS_TXT, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) == 2:
                username, password_hash = row[0], row[1]
                try:
                    # We insert the hash directly here, bypassing the register_user function
                    add_user(conn, username, password_hash)
                except Exception as e:
                    print(f"Could not add user {username}: {e}")


def load_records(conn):
    """Read raw.csv and insert into the database."""
    if not RAW_CSV.exists():
        print(f"Skipping records: {RAW_CSV.name} not found.")
        return

    print("Loading records...")
    df = pd.read_csv(RAW_CSV)
    save_records(conn, df)
    print(f"Saved {len(df)} records.")


def main():
    print("Connecting to database...")
    conn = connect_database()
    
    print("Creating tables...")
    create_user_table(conn)
    
    load_users(conn)
    load_records(conn)
    
    conn.close()
    print("Done!")


if __name__ == "__main__":
    main()