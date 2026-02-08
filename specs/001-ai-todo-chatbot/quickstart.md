# Quickstart Guide: AI-Powered Todo Chatbot

## Overview
This guide provides instructions to set up and run the AI-Powered Todo Chatbot locally for development and testing.

## Prerequisites
- Python 3.11+
- pip package manager
- Access to a Neon PostgreSQL database
- Access to Qwen-compatible AI model API
- Better Auth credentials (if using authentication)

## Environment Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

If no requirements.txt exists yet, install the required packages:
```bash
pip install fastapi uvicorn sqlmodel python-multipart openai-agent-sdk official-mcp-sdk better-auth psycopg2-binary
```

## Configuration

### 1. Environment Variables
Create a `.env` file in the project root with the following variables:

```env
DATABASE_URL=postgresql://username:password@neon-host.region.neon.tech/dbname
QWEN_API_KEY=your-qwen-api-key
QWEN_BASE_URL=https://api.qwen.com/v1  # Adjust as needed
BETTER_AUTH_SECRET=your-better-auth-secret
BETTER_AUTH_URL=http://localhost:8000  # Or your deployed URL
```

### 2. Database Setup
Initialize the database with the required tables:

```bash
# Run database migrations (exact command depends on your migration setup)
python -m src.database.init
```

## Running the Application

### 1. Start the Backend Server
```bash
uvicorn src.main:app --reload --port 8000
```

### 2. Start the MCP Server (if separate)
```bash
python -m src.mcp_tools.server
```

The application will be available at `http://localhost:8000`.

## API Endpoints

### Chat Endpoint
- `POST /api/{user_id}/chat` - Main endpoint for chat interactions

### MCP Tool Endpoints (Internal)
- `POST /mcp/tools/add_task` - Add a new task
- `POST /mcp/tools/list_tasks` - List tasks
- `POST /mcp/tools/complete_task` - Complete a task
- `POST /mcp/tools/delete_task` - Delete a task
- `POST /mcp/tools/update_task` - Update a task

## Testing

### 1. Run Unit Tests
```bash
pytest tests/unit/
```

### 2. Run Integration Tests
```bash
pytest tests/integration/
```

### 3. Run Contract Tests
```bash
pytest tests/contract/
```

## Development Workflow

### 1. Making Changes
1. Create a new branch: `git checkout -b feature/your-feature-name`
2. Make your changes following the architecture guidelines
3. Update tests as needed
4. Run tests to ensure everything works: `pytest`
5. Commit and push your changes
6. Create a pull request

### 2. Architecture Guidelines
- All task mutations must go through MCP tools
- Server must remain stateless
- Database is the single source of truth
- AI agent should not access database directly
- Follow the defined data models and API contracts

## Troubleshooting

### Common Issues

1. **Database Connection Errors**
   - Verify your DATABASE_URL is correct
   - Ensure your Neon PostgreSQL database is accessible
   - Check that the required tables exist

2. **AI Model Access Errors**
   - Verify your QWEN_API_KEY is correct
   - Check that your API endpoint is accessible
   - Ensure you have sufficient quota/permissions

3. **Authentication Issues**
   - Verify your Better Auth configuration
   - Check that authentication middleware is properly set up

### Useful Commands

- Check application health: `curl http://localhost:8000/health`
- View API documentation: `http://localhost:8000/docs`
- Check MCP tools: `http://localhost:8000/mcp-tools/health`

## Next Steps

1. Explore the API documentation at `/docs`
2. Review the data models in `src/models/`
3. Understand the MCP tools in `src/mcp_tools/`
4. Look at existing tests in `tests/` for examples