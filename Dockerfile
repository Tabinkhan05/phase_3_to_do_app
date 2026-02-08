# Multi-stage build for the Todo AI Chatbot backend
FROM python:3.11-slim AS backend-base

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copy and install Python dependencies
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Backend production stage
FROM backend-base AS backend-prod

COPY backend/ .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

# Frontend build stage
FROM node:18-alpine AS frontend-build

WORKDIR /app

# Copy frontend files
COPY frontend/package*.json ./
COPY frontend/vite.config.js ./
COPY frontend/tsconfig*.json ./
COPY frontend/index.html ./
COPY frontend/public ./public
COPY frontend/src ./src

# Install and build frontend
RUN npm install
RUN npm run build

# Final stage - combining backend and frontend
FROM backend-prod

# Copy built frontend to backend static files directory
COPY --from=frontend-build /app/dist /app/static

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1