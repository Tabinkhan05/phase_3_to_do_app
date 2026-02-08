<!-- 
Sync Impact Report:
- Version change: N/A → 1.0.0 (initial constitution)
- Modified principles: N/A (new constitution)
- Added sections: All sections (new constitution)
- Removed sections: N/A
- Templates requiring updates: 
  - ✅ plan-template.md: Constitution Check section remains generic
  - ✅ spec-template.md: No specific constitution references to update
  - ✅ tasks-template.md: No specific constitution references to update
- Follow-up TODOs: None
-->

# Todo AI Chatbot Constitution

## Core Principles

### Stateless Design
All state must be stored in database, not in server memory

### MCP-First
All task operations must go through MCP tools

### Natural Language
Users should interact in conversational English

### Database Persistence
Neon PostgreSQL for all data storage

### Qwen Integration
Use Qwen models through their compatible SDK

### Friendly Confirmation
Provide friendly confirmation messages for all user actions

## Technology Stack

Frontend: React with OpenAI ChatKit-style interface (adapted for Qwen)
Backend: Python FastAPI with async/await support
AI Framework: Qwen Python SDK (similar interface to OpenAI SDK)
MCP Server: Official MCP SDK with custom tools
Database: Neon PostgreSQL (serverless) with SQLModel ORM
Authentication: Better Auth for user management

## Development Workflow

Stateless chat endpoint at POST /api/{user_id}/chat
Conversation history stored in database
MCP tools store/retrieve from database
Qwen agent uses MCP tools for task operations
Database Models: Task, Conversation, and Message tables using SQLModel
MCP Tools: add_task, list_tasks, complete_task, delete_task, update_task

## Governance

All PRs/reviews must verify compliance with stateless design and MCP-first principles; All database operations must go through SQLModel ORM; New features must include appropriate MCP tools; Architecture changes require team approval

**Version**: 1.0.0 | **Ratified**: 2026-02-08 | **Last Amended**: 2026-02-08