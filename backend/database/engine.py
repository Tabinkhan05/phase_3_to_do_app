"""
Database engine and session configuration for the Todo AI Chatbot.

This module sets up the async database engine and session for Neon PostgreSQL.
"""

from typing import AsyncGenerator
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine
from sqlalchemy.orm import sessionmaker
from ..models import *


class DatabaseEngine:
    """Database engine configuration for Neon PostgreSQL."""
    
    def __init__(self, database_url: str):
        """
        Initialize the database engine.
        
        Args:
            database_url: URL for the database connection
        """
        self.database_url = database_url
        self.engine: AsyncEngine = None
        self.async_session: sessionmaker = None
        
    def setup_engine(self) -> AsyncEngine:
        """
        Set up the async database engine.
        
        Returns:
            AsyncEngine instance
        """
        # Create the async engine with Neon-specific settings
        self.engine = create_async_engine(
            self.database_url,
            # Neon-specific connection pool settings
            pool_size=20,
            max_overflow=30,
            pool_pre_ping=True,
            pool_recycle=300,
            echo=False  # Set to True for SQL query logging
        )
        
        # Create async session factory
        self.async_session = sessionmaker(
            self.engine, 
            class_=AsyncSession, 
            expire_on_commit=False
        )
        
        return self.engine
        
    async def create_tables(self):
        """Create all database tables based on registered models."""
        async with self.engine.begin() as conn:
            await conn.run_sync(SQLModel.metadata.create_all)
            
    async def dispose(self):
        """Dispose of the database engine."""
        await self.engine.dispose()


# Global database engine instance
db_engine = None


def get_db_engine(database_url: str) -> DatabaseEngine:
    """
    Get the database engine instance.
    
    Args:
        database_url: URL for the database connection
        
    Returns:
        DatabaseEngine instance
    """
    global db_engine
    if db_engine is None:
        db_engine = DatabaseEngine(database_url)
        db_engine.setup_engine()
    return db_engine


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Get an async database session.
    
    Yields:
        AsyncSession instance
    """
    global db_engine
    if db_engine is None:
        raise RuntimeError("Database engine not initialized. Call get_db_engine first.")
        
    async with db_engine.async_session() as session:
        yield session