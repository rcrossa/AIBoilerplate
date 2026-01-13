#!/bin/bash

# autocompletecv - Quick Start Script
# This script sets up and starts the entire application with Docker

set -e

echo "🚀 autocompletecv - Quick Start"
echo "================================"
echo ""

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Error: Docker is not running"
    echo "Please start Docker Desktop and try again"
    exit 1
fi

echo "✅ Docker is running"
echo ""

# Create .env file if it doesn't exist
if [ ! -f backend/.env ]; then
    echo "📝 Creating .env file from .env.example..."
    cp backend/.env.example backend/.env
    echo "✅ Created backend/.env"
    echo ""
fi

# Start Docker Compose
echo "🐳 Starting Docker containers..."
echo ""
docker-compose up -d

echo ""
echo "⏳ Waiting for services to be healthy..."
echo ""

# Wait for Ollama to be ready
echo "Waiting for Ollama..."
until docker exec autocompletecv-ollama curl -f http://localhost:11434/api/tags > /dev/null 2>&1; do
    sleep 2
done
echo "✅ Ollama is ready"

# Pull llama3 model if not already present
echo ""
echo "📥 Pulling llama3 model (this may take a while the first time)..."
docker exec autocompletecv-ollama ollama pull llama3

echo ""
echo "✅ All services are running!"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📊 Service Status:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🤖 Ollama:    http://localhost:11434"
echo "🗄️  PostgreSQL: localhost:5432"
echo "🔴 Redis:      localhost:6379"
echo "🐍 Backend:    http://localhost:8000"
echo "⚛️  Frontend:   http://localhost:5173"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "🌐 Open your browser to: http://localhost:5173"
echo ""
echo "📖 API Documentation: http://localhost:8000/docs"
echo "🔍 LLM Info: http://localhost:8000/api/v1/llm-info"
echo ""
echo "To stop all services: docker-compose down"
echo "To view logs: docker-compose logs -f"
echo ""
