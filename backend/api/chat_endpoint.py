"""
Chat endpoint for the Todo AI Chatbot.

This module implements the stateless POST /api/{user_id}/chat endpoint that:
- Authenticates the user
- Loads conversation history from DB
- Appends new user message
- Calls the Todo Agent
- Persists assistant response in DB
- Returns JSON response with conversation_id, response, and tool_calls
"""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from typing import Dict, Any, List
from datetime import datetime
import json

from sqlmodel import select
from sqlalchemy.exc import SQLAlchemyError
from backend.database.engine import get_async_session
from backend.models import Conversation, Message
from backend.services.ai_agent import AgentService
from backend.mcp_tools.server import mcp_server
from backend.models.message import RoleEnum


router = APIRouter(prefix="/api", tags=["chat"])


async def get_or_create_conversation(
    user_id: str, 
    session
) -> Conversation:
    """
    Get the most recent conversation for the user, or create a new one if none exists.
    
    Args:
        user_id: ID of the user
        session: Async database session
        
    Returns:
        Conversation object
    """
    # Try to get the most recent conversation for the user
    statement = (
        select(Conversation)
        .where(Conversation.user_id == user_id)
        .order_by(Conversation.updated_at.desc())
        .limit(1)
    )
    
    result = await session.exec(statement)
    conversation = result.first()
    
    # If no conversation exists, create a new one
    if not conversation:
        conversation = Conversation(
            user_id=user_id,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        session.add(conversation)
        await session.commit()
        await session.refresh(conversation)
    
    return conversation


async def load_conversation_history(
    conversation_id: int,
    session
) -> List[Dict[str, Any]]:
    """
    Load conversation history from the database.
    
    Args:
        conversation_id: ID of the conversation
        session: Async database session
        
    Returns:
        List of message dictionaries
    """
    statement = (
        select(Message)
        .where(Message.conversation_id == conversation_id)
        .order_by(Message.created_at.asc())
    )
    
    result = await session.exec(statement)
    messages = result.all()
    
    # Convert messages to the format expected by the AI agent
    history = []
    for msg in messages:
        history.append({
            "role": msg.role.value,
            "content": msg.content,
            "timestamp": msg.created_at.isoformat()
        })
    
    return history


async def save_message_to_db(
    user_id: str,
    conversation_id: int,
    role: RoleEnum,
    content: str,
    session
) -> Message:
    """
    Save a message to the database.
    
    Args:
        user_id: ID of the user
        conversation_id: ID of the conversation
        role: Role of the message sender (user/assistant)
        content: Content of the message
        session: Async database session
        
    Returns:
        Saved Message object
    """
    message = Message(
        user_id=user_id,
        conversation_id=conversation_id,
        role=role,
        content=content,
        created_at=datetime.utcnow()
    )
    
    session.add(message)
    await session.commit()
    await session.refresh(message)
    
    return message


@router.post("/{user_id}/chat")
async def chat_endpoint(
    user_id: str,
    message_data: Dict[str, Any],
    session=Depends(get_async_session)
):
    """
    Stateless chat endpoint that processes user messages and returns AI responses.
    
    Args:
        user_id: ID of the authenticated user
        message_data: Dictionary containing the user's message
        session: Async database session (injected)
        
    Returns:
        JSON response with conversation_id, response, and tool_calls
    """
    try:
        # Validate input
        if "message" not in message_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Missing 'message' in request body"
            )
        
        user_message = message_data["message"]
        
        # Get or create conversation for the user
        conversation = await get_or_create_conversation(user_id, session)
        
        # Save the user's message to the database
        await save_message_to_db(
            user_id=user_id,
            conversation_id=conversation.id,
            role=RoleEnum.user,
            content=user_message,
            session=session
        )
        
        # Load conversation history
        conversation_history = await load_conversation_history(conversation.id, session)
        
        # Initialize the agent service
        agent_service = AgentService(mcp_server)
        
        # Process the user message through the AI agent
        agent_response = await agent_service.process_user_message(
            user_id=user_id,
            message=user_message,
            conversation_history=conversation_history
        )
        
        # Extract response and tool calls from agent
        response_text = agent_response.get("response", "")
        tool_calls = agent_response.get("tool_calls", [])
        
        # Save the assistant's response to the database
        await save_message_to_db(
            user_id=user_id,
            conversation_id=conversation.id,
            role=RoleEnum.assistant,
            content=response_text,
            session=session
        )
        
        # Update conversation's updated_at timestamp
        conversation.updated_at = datetime.utcnow()
        session.add(conversation)
        await session.commit()
        
        # Return the response
        return JSONResponse(
            status_code=200,
            content={
                "conversation_id": conversation.id,
                "response": response_text,
                "tool_calls": tool_calls
            }
        )
        
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except SQLAlchemyError as e:
        # Handle database errors
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {str(e)}"
        )
    except Exception as e:
        # Handle other errors
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )