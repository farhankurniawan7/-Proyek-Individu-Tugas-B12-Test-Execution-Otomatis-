"""
Seed data script for testing the application.
Run this after creating the database to populate it with sample data.
"""

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models import User, Task, Base
from app.core.security import get_password_hash
from datetime import datetime, timedelta


def seed_database():
    """Populate database with sample data for testing"""
    
    # Create all tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Check if data already exists
        existing_users = db.query(User).count()
        if existing_users > 0:
            print("Database already seeded. Skipping...")
            return
        
        # Create sample users
        user1 = User(
            username="johndoe",
            email="john@example.com",
            password_hash=get_password_hash("password123"),
            created_at=datetime.utcnow()
        )
        
        user2 = User(
            username="janedoe",
            email="jane@example.com",
            password_hash=get_password_hash("password456"),
            created_at=datetime.utcnow()
        )
        
        db.add_all([user1, user2])
        db.commit()
        db.refresh(user1)
        db.refresh(user2)
        
        print(f"✓ Created users: {user1.username}, {user2.username}")
        
        # Create sample tasks for user1
        tasks_user1 = [
            Task(
                title="Complete Python Project",
                description="Finish the FastAPI project with authentication",
                status=False,
                user_id=user1.id,
                created_at=datetime.utcnow() - timedelta(days=5)
            ),
            Task(
                title="Study for Exam",
                description="Prepare for the database design exam",
                status=False,
                user_id=user1.id,
                created_at=datetime.utcnow() - timedelta(days=3)
            ),
            Task(
                title="Submit Assignment",
                description="Submit web development assignment",
                status=True,
                user_id=user1.id,
                created_at=datetime.utcnow() - timedelta(days=7)
            ),
            Task(
                title="Review Code",
                description="Review peer's code for the project",
                status=False,
                user_id=user1.id,
                created_at=datetime.utcnow() - timedelta(days=2)
            ),
            Task(
                title="Update Documentation",
                description="Update project README and API documentation",
                status=False,
                user_id=user1.id,
                created_at=datetime.utcnow() - timedelta(days=1)
            ),
        ]
        
        db.add_all(tasks_user1)
        db.commit()
        print(f"✓ Created {len(tasks_user1)} tasks for {user1.username}")
        
        # Create sample tasks for user2
        tasks_user2 = [
            Task(
                title="React Components",
                description="Build reusable React components library",
                status=False,
                user_id=user2.id,
                created_at=datetime.utcnow() - timedelta(days=4)
            ),
            Task(
                title="Test Coverage",
                description="Write unit tests for frontend components",
                status=True,
                user_id=user2.id,
                created_at=datetime.utcnow() - timedelta(days=6)
            ),
            Task(
                title="Performance Optimization",
                description="Optimize application performance",
                status=False,
                user_id=user2.id,
                created_at=datetime.utcnow() - timedelta(days=2)
            ),
        ]
        
        db.add_all(tasks_user2)
        db.commit()
        print(f"✓ Created {len(tasks_user2)} tasks for {user2.username}")
        
        # Print statistics
        total_users = db.query(User).count()
        total_tasks = db.query(Task).count()
        print(f"\n✓ Database seeded successfully!")
        print(f"  Total Users: {total_users}")
        print(f"  Total Tasks: {total_tasks}")
        print("\nTest Credentials:")
        print("  User 1: johndoe / password123")
        print("  User 2: janedoe / password456")
        
    except Exception as e:
        print(f"✗ Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
