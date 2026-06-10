import pytest
from fastapi.testclient import TestClient
from app.models.task import Task

def test_add_task_success(client: TestClient, auth_headers):
    """Test successfully adding a new task."""
    response = client.post(
        "/api/tasks/",
        json={"title": "New Task", "description": "This is a new task"},
        headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "New Task"
    assert data["description"] == "This is a new task"
    assert data["status"] is False

def test_add_task_without_title(client: TestClient, auth_headers):
    """Test adding a task without a title (should fail)."""
    response = client.post(
        "/api/tasks/",
        json={"description": "No title task"},
        headers=auth_headers
    )
    assert response.status_code == 422  # Pydantic validation error

def test_edit_task_success(client: TestClient, auth_headers, db_session, test_user):
    """Test successfully editing an existing task."""
    # First, create a task directly in the DB
    task = Task(title="Old Title", description="Old Desc", user_id=test_user.id)
    db_session.add(task)
    db_session.commit()
    db_session.refresh(task)
    
    response = client.put(
        f"/api/tasks/{task.id}",
        json={"title": "Updated Title", "description": "Updated Desc"},
        headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["description"] == "Updated Desc"

def test_edit_task_not_found(client: TestClient, auth_headers):
    """Test editing a task that doesn't exist."""
    response = client.put(
        "/api/tasks/9999",
        json={"title": "Updated Title"},
        headers=auth_headers
    )
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()

def test_delete_task_success(client: TestClient, auth_headers, db_session, test_user):
    """Test successfully deleting a task."""
    task = Task(title="To Delete", description="Desc", user_id=test_user.id)
    db_session.add(task)
    db_session.commit()
    db_session.refresh(task)
    
    response = client.delete(
        f"/api/tasks/{task.id}",
        headers=auth_headers
    )
    assert response.status_code == 200
    
    # Verify it's gone
    deleted = db_session.query(Task).filter(Task.id == task.id).first()
    assert deleted is None

def test_delete_task_not_found(client: TestClient, auth_headers):
    """Test deleting a task that doesn't exist."""
    response = client.delete(
        "/api/tasks/9999",
        headers=auth_headers
    )
    assert response.status_code == 404

def test_update_task_status_completed(client: TestClient, auth_headers, db_session, test_user):
    """Test marking a task as completed."""
    task = Task(title="Complete Me", description="Desc", user_id=test_user.id)
    db_session.add(task)
    db_session.commit()
    db_session.refresh(task)
    
    response = client.put(
        f"/api/tasks/{task.id}",
        json={"status": True},
        headers=auth_headers
    )
    assert response.status_code == 200
    assert response.json()["status"] is True

def test_get_tasks(client: TestClient, auth_headers, db_session, test_user):
    """Test getting all tasks for current user."""
    # Create multiple tasks
    task1 = Task(title="Task 1", description="Desc 1", user_id=test_user.id)
    task2 = Task(title="Task 2", description="Desc 2", user_id=test_user.id, status=True)
    db_session.add_all([task1, task2])
    db_session.commit()
    
    response = client.get("/api/tasks", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2
    titles = [t["title"] for t in data]
    assert "Task 1" in titles
    assert "Task 2" in titles

def test_get_task_success(client: TestClient, auth_headers, db_session, test_user):
    """Test getting a specific task."""
    task = Task(title="Specific Task", description="Desc", user_id=test_user.id)
    db_session.add(task)
    db_session.commit()
    db_session.refresh(task)
    
    response = client.get(f"/api/tasks/{task.id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Specific Task"

def test_get_task_not_found(client: TestClient, auth_headers):
    """Test getting a task that doesn't exist."""
    response = client.get("/api/tasks/9999", headers=auth_headers)
    assert response.status_code == 404

def test_get_dashboard_stats(client: TestClient, auth_headers, db_session, test_user):
    """Test getting dashboard stats."""
    # Add a mix of completed and uncompleted tasks
    task1 = Task(title="Task 1", description="Desc", user_id=test_user.id, status=False)
    task2 = Task(title="Task 2", description="Desc", user_id=test_user.id, status=True)
    db_session.add_all([task1, task2])
    db_session.commit()
    
    response = client.get("/api/tasks/dashboard/stats", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "total_tasks" in data
    assert "completed_tasks" in data
    assert "active_tasks" in data
    assert data["total_tasks"] >= 2
    assert data["completed_tasks"] >= 1
    assert data["active_tasks"] >= 1
