# Agent Specification

## Overview
This document specifies the behavior and interface for the AI agent in the Todo AI Chatbot system.

## Requirements
- Accept natural language input from users
- Interpret intent to perform task operations
- Select correct MCP tool based on user request
- Chain tools when required (e.g. list → delete)
- Always confirm actions when appropriate
- Gracefully handle errors
- Never hallucinate task IDs or other data not present in the database

## Interface
- Input: Natural language string from user
- Context: User ID, conversation history
- Output: Response text and/or MCP tool calls

## Behavior Rules
- Detect intent from natural language
- Select correct MCP tool
- Chain tools when required
- Always confirm actions
- Gracefully handle errors
- Never hallucinate task IDs