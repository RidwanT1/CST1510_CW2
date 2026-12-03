"""
records.py - Week 10: your API data, now in the database.
"""

import pandas as pd


def save_records(conn, df, table_name="records"):
    """Write a DataFrame to the database."""
    df.to_sql(table_name, conn, if_exists="replace", index=False)


def get_records(conn, table_name="records"):
    """Read a database table into a DataFrame."""
    return pd.read_sql(f"SELECT * FROM {table_name}", conn)