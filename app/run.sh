#!/bin/bash
# Run the FastAPI server

cd "$(dirname "$0")"

# Check for virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate venv
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Install playwright browsers (first run only)
if [ ! -d ~/.cache/ms-playwright ]; then
    echo "Installing Playwright browsers (first time only)..."
    playwright install firefox
fi

# Check for .env
if [ ! -f ".env" ]; then
    echo "⚠️  No .env file found. Copy .env.example to .env and add your API keys."
    exit 1
fi

# Run server
echo ""
echo "⚡ Starting RE Marketing Generator API..."
echo "   Docs: http://localhost:8000/docs"
echo ""

python main.py
