"""Initial migration for the Todo AI Chatbot database models.

Revision ID: 001_initial_models
Revises: 
Create Date: 2026-02-08 13:55:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
import sqlmodel

# revision identifiers, used by Alembic.
revision: str = '001_initial_models'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create Task table
    op.create_table('task',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.String(), nullable=False),
        sa.Column('title', sa.String(), nullable=False),
        sa.Column('description', sa.String(), nullable=True),
        sa.Column('completed', sa.Boolean(), nullable=False, default=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.Index('ix_task_user_id', 'user_id'),  # Index on user_id
        sa.PrimaryKeyConstraint('id')
    )
    
    # Create Conversation table
    op.create_table('conversation',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.String(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.Index('ix_conversation_user_id', 'user_id'),  # Index on user_id
        sa.PrimaryKeyConstraint('id')
    )
    
    # Create Message table
    op.create_table('message',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.String(), nullable=False),
        sa.Column('conversation_id', sa.Integer(), nullable=False),
        sa.Column('role', sa.Enum('user', 'assistant', name='role_enum'), nullable=False),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Index('ix_message_user_id', 'user_id'),  # Index on user_id
        sa.Index('ix_message_conversation_id', 'conversation_id'),  # Index on conversation_id
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['conversation_id'], ['conversation.id'], )
    )


def downgrade() -> None:
    # Drop Message table first (due to foreign key constraint)
    op.drop_table('message')
    
    # Drop Conversation table
    op.drop_table('conversation')
    
    # Drop Task table
    op.drop_table('task')
    
    # Drop the enum type
    op.execute("DROP TYPE IF EXISTS role_enum;")