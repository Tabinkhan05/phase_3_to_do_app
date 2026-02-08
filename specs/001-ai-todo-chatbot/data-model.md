# Data Model: AI-Powered Todo Chatbot

## Overview
This document defines the database schema for the AI-Powered Todo Chatbot, specifying the entities, their attributes, relationships, and validation rules.

## Entity Definitions

### Task
Represents a user's task with all necessary attributes for management.

**Fields:**
- `id` (Integer, Primary Key, Auto-increment): Unique identifier for the task
- `user_id` (String): Identifier for the user who owns the task
- `title` (String, Required): Title of the task (max 255 characters)
- `description` (String, Optional): Detailed description of the task (max 1000 characters)
- `completed` (Boolean, Default: False): Status indicating if the task is completed
- `created_at` (DateTime, Auto-generated): Timestamp when the task was created
- `updated_at` (DateTime, Auto-generated): Timestamp when the task was last updated

**Validation Rules:**
- `title` must not be empty
- `user_id` must exist and be valid
- `completed` can only be true/false

**State Transitions:**
- `completed` field can transition from `false` to `true` (complete_task operation)
- `completed` field can transition from `true` to `false` (update_task operation)

### Conversation
Represents a conversation session between a user and the AI chatbot.

**Fields:**
- `id` (Integer, Primary Key, Auto-increment): Unique identifier for the conversation
- `user_id` (String): Identifier for the user participating in the conversation
- `created_at` (DateTime, Auto-generated): Timestamp when the conversation was started
- `updated_at` (DateTime, Auto-generated): Timestamp when the conversation was last updated

**Validation Rules:**
- `user_id` must exist and be valid
- `created_at` is set when the conversation is initiated

### Message
Represents individual messages in a conversation, including both user inputs and AI responses.

**Fields:**
- `id` (Integer, Primary Key, Auto-increment): Unique identifier for the message
- `user_id` (String): Identifier for the user who sent the message
- `conversation_id` (Integer, Foreign Key): Reference to the conversation this message belongs to
- `role` (String, Enum: 'user'/'assistant'): Indicates whether the message is from the user or the assistant
- `content` (String, Required): The actual content of the message
- `created_at` (DateTime, Auto-generated): Timestamp when the message was created

**Validation Rules:**
- `user_id` must exist and be valid
- `conversation_id` must reference an existing conversation
- `role` must be either 'user' or 'assistant'
- `content` must not be empty

## Relationships

### Task ↔ User
- One-to-many relationship: One user can have many tasks
- Relationship: `user_id` in Task references User's identifier

### Conversation ↔ User
- One-to-many relationship: One user can have many conversations
- Relationship: `user_id` in Conversation references User's identifier

### Message ↔ Conversation
- One-to-many relationship: One conversation can have many messages
- Relationship: `conversation_id` in Message references Conversation's ID

### Message ↔ User
- One-to-many relationship: One user can send many messages
- Relationship: `user_id` in Message references User's identifier

## Indexes

### Task Table
- Index on `user_id` for efficient user-specific queries
- Index on `user_id` and `completed` for filtered queries (pending/completed)

### Conversation Table
- Index on `user_id` for efficient user-specific queries

### Message Table
- Index on `conversation_id` for efficient conversation history retrieval
- Index on `user_id` for efficient user-specific queries

## Constraints

1. **Referential Integrity**: Foreign key constraints ensure that:
   - Messages reference valid conversations
   - All records reference valid users

2. **Data Consistency**: 
   - `created_at` and `updated_at` fields are automatically managed
   - `updated_at` is updated whenever a record is modified

## Access Patterns

### Task Operations
- Retrieve all tasks for a user: Query by `user_id`
- Retrieve pending/completed tasks: Query by `user_id` and `completed` status
- Update task status: Modify `completed` field by `id` and `user_id`
- Create new task: Insert with `user_id`, `title`, and optional fields

### Conversation Operations
- Retrieve user's active conversation: Query by `user_id` with latest `updated_at`
- Create new conversation: Insert with `user_id`

### Message Operations
- Retrieve conversation history: Query by `conversation_id` ordered by `created_at`
- Add new message: Insert with `user_id`, `conversation_id`, `role`, and `content`