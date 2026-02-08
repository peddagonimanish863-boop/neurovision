#!/bin/bash
# NeuroVision Platform - Setup Script
# Automates initial setup of the complete system

set -e

echo "🚀 NeuroVision Platform - Setup Script"
echo "========================================"
echo ""

# Check Docker
echo "✓ Checking Docker installation..."
if ! command -v docker &> /dev/null; then
    echo "✗ Docker not found. Please install Docker."
    exit 1
fi

echo "✓ Docker found: $(docker --version)"
echo ""

# Check Docker Compose
echo "✓ Checking Docker Compose installation..."
if ! command -v docker-compose &> /dev/null; then
    echo "✗ Docker Compose not found. Please install Docker Compose."
    exit 1
fi

echo "✓ Docker Compose found: $(docker-compose --version)"
echo ""

# Setup Environment
echo "📝 Setting up environment..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✓ Created .env file - please edit with your settings"
else
    echo "✓ .env file already exists"
fi
echo ""

# Start Services
echo "🔧 Starting services..."
cd infrastructure/docker
docker-compose up -d
echo "✓ Services started in background"
echo ""

# Wait for services
echo "⏳ Waiting for services to be ready..."
sleep 30

echo "✓ Services ready!"
echo ""

# Initialize Database
echo "🗄️  Initializing database..."
docker-compose exec backend python -m alembic upgrade head
echo "✓ Database initialized"
echo ""

# Generate synthetic data
echo "📊 Generating synthetic EEG dataset..."
docker-compose exec backend python /app/ml-pipeline/scripts/generate_synthetic_data.py
echo "✓ Synthetic dataset created"
echo ""

# Success
echo "✅ Setup Complete!"
echo ""
echo "Access the platform at:"
echo "  🌐 Frontend: http://localhost:3000"
echo "  📚 API Docs: http://localhost:8000/api/docs"
echo "  🎛️  MinIO Console: http://localhost:9001"
echo ""
echo "Next steps:"
echo "  1. Open http://localhost:3000 in your browser"
echo "  2. Sign up with a test account"
echo "  3. Complete the calibration process"
echo "  4. View analytics and test predictions"
echo ""
