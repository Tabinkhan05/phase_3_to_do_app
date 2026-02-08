"""
Main entrypoint for the Todo AI Chatbot backend.

This file sets up the FastAPI application with all necessary configurations,
middleware, and route registrations.
"""

import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.database.config import DatabaseConfig
from backend.api.chat_endpoint import router as chat_router
import os


# Initialize database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/dbname")
db_config = DatabaseConfig(DATABASE_URL)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Handle startup and shutdown events.
    """
    # Startup
    print("Starting Todo AI Chatbot backend...")
    
    # Initialize database
    db_config.setup_async_engine()
    await db_config.create_tables_async()
    
    yield
    
    # Shutdown
    print("Shutting down Todo AI Chatbot backend...")


# Create FastAPI app instance
app = FastAPI(
    title="Todo AI Chatbot API",
    description="AI-powered Todo chatbot with natural language task management",
    version="0.1.0",
    lifespan=lifespan
)


# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include the chat router
app.include_router(chat_router)


@app.get("/")
async def root():
    """Root endpoint for health check."""
    return {"message": "Todo AI Chatbot Backend is running!"}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)