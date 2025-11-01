"""
Pytest configuration and shared fixtures
"""
import pytest
import os
import tempfile
import sqlite3
from pathlib import Path


@pytest.fixture
def temp_db():
    """
    Create a temporary database for testing
    
    Returns:
        Path to temporary database file
    """
    # Create temporary database file
    fd, db_path = tempfile.mkstemp(suffix='.db')
    os.close(fd)
    
    yield db_path
    
    # Cleanup
    if os.path.exists(db_path):
        os.remove(db_path)


@pytest.fixture
def db_connection(temp_db):
    """
    Create database connection for testing
    
    Args:
        temp_db: Temporary database path fixture
        
    Returns:
        SQLite connection
    """
    conn = sqlite3.connect(temp_db)
    conn.row_factory = sqlite3.Row
    yield conn
    conn.close()


@pytest.fixture
def sample_product_data():
    """Sample product data for testing"""
    return {
        "name": "Test Product",
        "price": 99.99,
        "stock": 10,
        "category": "Electronics",
        "description": "Test product description",
    }


@pytest.fixture
def sample_user_data():
    """Sample user data for testing"""
    return {
        "email": "test@example.com",
        "password": "SecurePass123!",
        "first_name": "Test",
        "last_name": "User",
    }


@pytest.fixture
def sample_order_data():
    """Sample order data for testing"""
    return {
        "user_id": 1,
        "items": [
            {"product_id": 1, "quantity": 2},
            {"product_id": 2, "quantity": 1},
        ],
        "shipping_address": {
            "street": "123 Test St",
            "city": "Test City",
            "state": "TS",
            "zip_code": "12345",
            "country": "United States",
        },
        "payment_method": "credit_card",
    }

