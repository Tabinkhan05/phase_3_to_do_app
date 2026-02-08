"""
Task model for the Todo AI Chatbot.

This model represents a user's task with all necessary attributes for management.
"""

from datetime import datetime
from typing import Optional
from sqlmodel import Field, SQLModel


class TaskBase(SQLModel):
    """Base class for Task model with shared attributes."""
    user_id: str = Field(index=True)
    title: str
    description: Optional[str] = None
    completed: bool = Field(default=False)


class Task(TaskBase, table=True):
    """Task model representing a user's task."""
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    def __setattr__(self, name, value):
        """Override to update updated_at when any field is changed."""
        if name != "updated_at":
            super().__setattr__("updated_at", datetime.utcnow())
        super().__setattr__(name, value)