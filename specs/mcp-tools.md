# MCP Tools Specification

## Overview
This document specifies the MCP (Model Context Protocol) tools that will be used by the AI agent to perform task operations.

## Tools

### add_task
- **Inputs**: user_id (string), title (string), description (optional)
- **Output**: task_id, status, title
- **Description**: Creates a new task for the user

### list_tasks
- **Inputs**: user_id (string), status (all | pending | completed)
- **Output**: array of task objects
- **Description**: Retrieves a list of tasks for the user based on status filter

### complete_task
- **Inputs**: user_id (string), task_id (integer)
- **Output**: task_id, status, title
- **Description**: Marks a task as completed

### delete_task
- **Inputs**: user_id (string), task_id (integer)
- **Output**: task_id, status, title
- **Description**: Deletes a task

### update_task
- **Inputs**: user_id (string), task_id (integer), title? (optional), description? (optional)
- **Output**: task_id, status, title
- **Description**: Updates the details of a task

## Architecture Rules
- All task mutations must go through MCP tools
- Tools must be stateless and DB-backed
- AI agent may not access database directly
- Tools must validate inputs before performing operations
- Tools must return appropriate responses as specified