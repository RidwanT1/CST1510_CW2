import sqlite3
import pytest
import pandas as pd
from app_model.users import generate_hash, is_valid_hash, register_user, login_user
from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.ai import build_data_summary

@pytest.fixture
def test_db():
    """Creates a temporary in-memory database for each test so we don't mess up the real app.db"""
    conn = sqlite3.connect(":memory:")
    create_user_table(conn)
    yield conn
    conn.close()

# --- Security & Hashing Tests ---

def test_hash_is_not_plaintext():
    """Test 1: Ensure the generated hash is not the same as the password."""
    password = "SuperSecretPassword123"
    hashed = generate_hash(password)
    assert hashed != password

def test_valid_hash_returns_true():
    """Test 2: Ensure a correct password validates against its hash."""
    password = "SuperSecretPassword123"
    hashed = generate_hash(password)
    assert is_valid_hash(password, hashed) is True

def test_invalid_hash_returns_false():
    """Test 3: Ensure a wrong password fails validation."""
    password = "SuperSecretPassword123"
    wrong_password = "WrongPassword!"
    hashed = generate_hash(password)
    assert is_valid_hash(wrong_password, hashed) is False

# --- Database & User Logic Tests ---

def test_register_user_success(test_db):
    """Test 4: Ensure a new user can be registered successfully."""
    success, message = register_user(test_db, "testuser", "password123")
    assert success is True
    assert "Registered" in message

def test_register_duplicate_user_fails(test_db):
    """Test 5: Ensure the database blocks duplicate usernames."""
    register_user(test_db, "testuser", "password123")
    success, message = register_user(test_db, "testuser", "newpassword")
    assert success is False
    assert "already taken" in message

def test_register_short_password_fails(test_db):
    """Test 6: Ensure passwords under 8 characters are rejected."""
    success, message = register_user(test_db, "newuser", "short")
    assert success is False
    assert "8 characters" in message

def test_login_success(test_db):
    """Test 7: Ensure a registered user can log in with correct credentials."""
    register_user(test_db, "loginuser", "securepassword")
    success, message = login_user(test_db, "loginuser", "securepassword")
    assert success is True
    assert "Welcome" in message

def test_login_wrong_password(test_db):
    """Test 8: Ensure login fails with a bad password."""
    register_user(test_db, "loginuser", "securepassword")
    success, message = login_user(test_db, "loginuser", "wrongpassword")
    assert success is False
    assert "Wrong" in message

# --- AI Data Summary Test ---

def test_build_data_summary_contains_columns():
    """Test 9: Ensure the AI summary accurately describes the dataframe."""
    # Create a tiny fake dataframe for testing
    df = pd.DataFrame({
        "name": ["Alice", "Bob"],
        "age": [25, 30]
    })
    summary = build_data_summary(df)
    
    # Check that the summary includes the row count, columns, and sample data
    assert "2 rows" in summary
    assert "name" in summary
    assert "age" in summary
    assert "Alice" in summary