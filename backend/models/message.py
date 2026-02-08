"""
Message model for the Todo AI Chatbot.

This model represents individual messages in a conversation, including both user inputs and AI responses.
"""

from datetime import datetime
from enum import Enum
from typing import Optional
from sqlmodel import Field, SQLModel, Relationship
from .conversation import Conversation


class RoleEnum(str, Enum):
    """Enumeration for message roles."""
    user = "user"
    assistant = "assistant"


class MessageBase(SQLModel):
    """Base class for Message model with shared attributes."""
    user_id: str = Field(index=True)
    conversation_id: int = Field(foreign_key="conversation.id")
    role: RoleEnum
    content: str


class Message(MessageBase, table=True):
    """Message model representing individual messages in a conversation."""
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship to conversation
    conversation: Optional[Conversation] = Relationship(back_populates="messages")