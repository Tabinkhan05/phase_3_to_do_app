"""
Conversation model for the Todo AI Chatbot.

This model represents a conversation session between a user and the AI chatbot.
"""

from datetime import datetime
from typing import Optional
from sqlmodel import Field, SQLModel


class ConversationBase(SQLModel):
    """Base class for Conversation model with shared attributes."""
    user_id: str = Field(index=True)


class Conversation(ConversationBase, table=True):
    """Conversation model representing a conversation session."""
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    def __setattr__(self, name, value):
        """Override to update updated_at when any field is changed."""
        if name != "updated_at":
            super().__setattr__("updated_at", datetime.utcnow())
        super().__setattr__(name, value)