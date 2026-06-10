from sqlalchemy.orm import Session
from typing import List
from app.models import Task, User
from app.schemas import TaskCreate, TaskUpdate
from fastapi import HTTPException, status


class TaskService:
    @staticmethod
    def get_user_tasks(db: Session, user_id: int) -> List[Task]:
        """Get all tasks for a user"""
        # Verify user exists
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        return db.query(Task).filter(Task.user_id == user_id).order_by(Task.created_at.desc()).all()
    
    @staticmethod
    def get_task(db: Session, task_id: int, user_id: int) -> Task:
        """Get a specific task by ID (verify ownership)"""
        task = db.query(Task).filter(
            Task.id == task_id,
            Task.user_id == user_id
        ).first()
        
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        
        return task
    
    @staticmethod
    def create_task(db: Session, user_id: int, task_create: TaskCreate) -> Task:
        """Create a new task"""
        # Verify user exists
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        db_task = Task(
            title=task_create.title,
            description=task_create.description,
            user_id=user_id
        )
        
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
        
        return db_task
    
    @staticmethod
    def update_task(db: Session, task_id: int, user_id: int, task_update: TaskUpdate) -> Task:
        """Update a task"""
        task = db.query(Task).filter(
            Task.id == task_id,
            Task.user_id == user_id
        ).first()
        
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        
        if task_update.title is not None:
            task.title = task_update.title
        
        if task_update.description is not None:
            task.description = task_update.description
        
        if task_update.status is not None:
            task.status = task_update.status
        
        db.commit()
        db.refresh(task)
        
        return task
    
    @staticmethod
    def delete_task(db: Session, task_id: int, user_id: int) -> None:
        """Delete a task"""
        task = db.query(Task).filter(
            Task.id == task_id,
            Task.user_id == user_id
        ).first()
        
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        
        db.delete(task)
        db.commit()
    
    @staticmethod
    def get_dashboard_stats(db: Session, user_id: int) -> dict:
        """Get dashboard statistics for a user"""
        # Verify user exists
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        total_tasks = db.query(Task).filter(Task.user_id == user_id).count()
        completed_tasks = db.query(Task).filter(
            Task.user_id == user_id,
            Task.status == True
        ).count()
        active_tasks = total_tasks - completed_tasks
        
        return {
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "active_tasks": active_tasks
        }
