"""
records.py - Week 10 & 11: your API data, now in the database.
"""
import pandas as pd

def save_records(conn, df, table_name="records"):
    """Write a DataFrame to the database."""
    df.to_sql(table_name, conn, if_exists="replace", index=False)

def get_all_records(conn, table_name="records"):
    """Read a database table into a DataFrame."""
    return pd.read_sql(f"SELECT * FROM {table_name}", conn)

def get_columns(conn, table_name="records"):
    """Return a list of column names from the table."""
    df = get_all_records(conn, table_name)
    return list(df.columns)

def count_records(conn, table_name="records"):
    """Return the number of rows in the table."""
    cur = conn.cursor()
    cur.execute(f"SELECT COUNT(*) FROM {table_name}")
    return cur.fetchone()[0]

def search_records(conn, column, text, table_name="records"):
    """Search for a partial text match in a specific column."""
    # Note: SQL injection is safe here because we validate the column name in the UI
    query = f"SELECT * FROM {table_name} WHERE {column} LIKE ?"
    return pd.read_sql(query, conn, params=(f"%{text}%",))