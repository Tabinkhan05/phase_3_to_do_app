"""
Database module.

This module handles database connections and configurations.
Now includes the SQLModel models and async engine setup.
"""

from typing import Optional
from sqlmodel import SQLModel, create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from ..models import *
from .engine import DatabaseEngine


class DatabaseConfig:
    """
    Configuration class for database connections.
    """
    
    def __init__(self, database_url: str):
        """
        Initialize database configuration.
        
        Args:
            database_url: URL for the database connection
        """
        self.database_url = database_url
        self.engine = None
        self.async_engine = None
        self.session_factory = None
        self.async_session_factory = None
        
    def setup_sync_engine(self):
        """
        Set up synchronous database engine.
        """
        self.engine = create_engine(self.database_url)
        return self.engine
        
    def setup_async_engine(self):
        """
        Set up asynchronous database engine.
        """
        # Use the new DatabaseEngine class for async operations
        db_engine = DatabaseEngine(self.database_url)
        self.async_engine = db_engine.setup_engine()
        return self.async_engine
        
    def create_tables(self):
        """
        Create all database tables based on registered models.
        """
        # Create tables synchronously
        SQLModel.metadata.create_all(self.engine)
        
    async def create_tables_async(self):
        """
        Create all database tables based on registered models (async version).
        """
        # Create tables asynchronously
        db_engine = DatabaseEngine(self.database_url)
        db_engine.setup_engine()
        await db_engine.create_tables()


# Example usage:
# db_config = DatabaseConfig("postgresql://user:pass@localhost/dbname")
# sync_engine = db_config.setup_sync_engine()
# async_engine = db_config.setup_async_engine()