# Todo AI Chatbot

An AI-powered Todo chatbot that enables natural language task management with a stateless FastAPI backend and MCP tools for all task operations.

## Architecture

This is a monorepo containing:

- `/frontend` - ChatKit-based frontend for the AI chatbot
- `/backend` - Python FastAPI backend with AI agent and MCP integration
- `/specs` - Specifications for agents and MCP tools
- `/migrations` - Database migration files

## Tech Stack

- Frontend: React with OpenAI ChatKit-style interface (adapted for Qwen)
- Backend: Python FastAPI with async/await support
- AI Framework: Qwen Python SDK (similar interface to OpenAI SDK)
- MCP Server: Official MCP SDK with custom tools
- Database: Neon PostgreSQL (serverless) with SQLModel ORM
- Authentication: Better Auth for user management

## Getting Started

See the quickstart guide in the specs directory for detailed setup instructions.