import pytest
from fastapi.testclient import TestClient

def test_register_success(client: TestClient):
    """Test successful user registration."""
    response = client.post(
        "/api/auth/register",
        json={
            "email": "newuser@example.com",
            "username": "newuser",
            "password": "password123"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "newuser@example.com"
    assert data["username"] == "newuser"
    assert "user_id" in data

def test_register_duplicate_email(client: TestClient, test_user):
    """Test registration with an already existing email."""
    response = client.post(
        "/api/auth/register",
        json={
            "email": "test@example.com",  # Email from test_user fixture
            "username": "anotheruser",
            "password": "password123"
        }
    )
    assert response.status_code == 400
    assert "Email already registered" in response.json()["detail"]

def test_register_empty_data(client: TestClient):
    """Test registration with missing data."""
    response = client.post(
        "/api/auth/register",
        json={
            "email": "",
            "username": "",
            "password": ""
        }
    )
    # FastAPI/Pydantic validation should catch this
    assert response.status_code == 422

def test_login_success(client: TestClient, test_user):
    """Test successful user login."""
    response = client.post(
        "/api/auth/login",
        json={
            "username": "testuser",
            "password": "password123"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_wrong_password(client: TestClient, test_user):
    """Test login with incorrect password."""
    response = client.post(
        "/api/auth/login",
        json={
            "username": "testuser",
            "password": "wrongpassword"
        }
    )
    assert response.status_code == 401
    assert "Invalid username or password" in response.json()["detail"]

def test_login_user_not_found(client: TestClient):
    """Test login with non-existent user."""
    response = client.post(
        "/api/auth/login",
        json={
            "username": "notfounduser",
            "password": "password123"
        }
    )
    assert response.status_code == 401
    assert "Invalid username or password" in response.json()["detail"]
