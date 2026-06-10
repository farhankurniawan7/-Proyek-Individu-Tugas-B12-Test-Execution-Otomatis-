import pytest
from fastapi.testclient import TestClient
from app.models.user import User

def test_get_profile_success(client: TestClient, auth_headers, test_user):
    """Test getting current user profile."""
    response = client.get("/api/users/me", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == test_user.id
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"

def test_get_profile_unauthorized(client: TestClient):
    """Test getting profile without auth token."""
    response = client.get("/api/users/me")
    assert response.status_code == 401
    assert "Authorization header missing" in response.json()["detail"]

def test_get_profile_invalid_token(client: TestClient):
    """Test getting profile with invalid auth token."""
    headers = {"Authorization": "Bearer invalid_token_value"}
    response = client.get("/api/users/me", headers=headers)
    assert response.status_code == 401
    assert "Invalid token" in response.json()["detail"]

def test_update_profile_success(client: TestClient, auth_headers):
    """Test updating user profile."""
    update_data = {
        "username": "updateduser",
        "email": "updated@example.com"
    }
    response = client.put("/api/users/me", json=update_data, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "updateduser"
    assert data["email"] == "updated@example.com"

def test_update_profile_duplicate_email(client: TestClient, auth_headers, db_session):
    """Test updating profile with an already registered email."""
    # Create another user first
    from app.core.security import get_password_hash
    other_user = User(
        email="other@example.com",
        username="otheruser",
        password_hash=get_password_hash("password")
    )
    db_session.add(other_user)
    db_session.commit()

    update_data = {
        "email": "other@example.com"
    }
    response = client.put("/api/users/me", json=update_data, headers=auth_headers)
    assert response.status_code == 400
    assert "Email already in use" in response.json()["detail"]

def test_update_profile_duplicate_username(client: TestClient, auth_headers, db_session):
    """Test updating profile with an already registered username."""
    # Create another user first
    from app.core.security import get_password_hash
    other_user = User(
        email="another@example.com",
        username="existinguser",
        password_hash=get_password_hash("password")
    )
    db_session.add(other_user)
    db_session.commit()

    update_data = {
        "username": "existinguser"
    }
    response = client.put("/api/users/me", json=update_data, headers=auth_headers)
    assert response.status_code == 400
    assert "Username already in use" in response.json()["detail"]
