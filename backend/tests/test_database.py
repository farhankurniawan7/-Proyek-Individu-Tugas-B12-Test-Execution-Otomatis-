import pytest
from app.models.user import User
from app.models.task import Task
from app.core.security import get_password_hash
from sqlalchemy import text

def test_database_connection(db_session):
    """Test that we can connect to the database and query it."""
    # Attempt a simple query
    result = db_session.execute(text("SELECT 1")).scalar()
    assert result == 1

def test_user_crud(db_session):
    """Test basic Create, Read, Update, Delete for User model."""
    # Create
    user = User(
        email="crud@example.com",
        username="cruduser",
        password_hash=get_password_hash("password")
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    
    assert user.id is not None
    assert user.email == "crud@example.com"
    
    # Read
    db_user = db_session.query(User).filter(User.email == "crud@example.com").first()
    assert db_user is not None
    assert db_user.username == "cruduser"
    
    # Update
    db_user.is_active = False
    db_session.commit()
    db_session.refresh(db_user)
    assert db_user.is_active is False
    
    # Delete
    db_session.delete(db_user)
    db_session.commit()
    
    deleted_user = db_session.query(User).filter(User.email == "crud@example.com").first()
    assert deleted_user is None

def test_task_crud(db_session, test_user):
    """Test basic Create, Read, Update, Delete for Task model."""
    # Create
    task = Task(
        title="Test Task",
        description="Task description",
        user_id=test_user.id
    )
    db_session.add(task)
    db_session.commit()
    db_session.refresh(task)
    
    assert task.id is not None
    assert task.title == "Test Task"
    assert task.status is False
    
    # Read
    db_task = db_session.query(Task).filter(Task.id == task.id).first()
    assert db_task is not None
    assert db_task.description == "Task description"
    assert db_task.user_id == test_user.id
    
    # Update
    db_task.status = True
    db_session.commit()
    db_session.refresh(db_task)
    assert db_task.status is True
    
    # Delete
    db_session.delete(db_task)
    db_session.commit()
    
    deleted_task = db_session.query(Task).filter(Task.id == task.id).first()
    assert deleted_task is None
