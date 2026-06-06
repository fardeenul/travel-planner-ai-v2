#!/bin/bash

# Setup script for Travel Planner Agent
# Run this to set up your development environment

echo "🌍 Travel Planner Agent - Setup Script"
echo "======================================"
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | grep -oP '\d+\.\d+')
required_version="3.8"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" = "$required_version" ]; then 
    echo "✓ Python $python_version found"
else
    echo "✗ Python 3.8+ required. Found: $python_version"
    exit 1
fi

# Create virtual environment
echo ""
echo "Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "⚠ Virtual environment already exists"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
echo "✓ Pip upgraded"

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt
echo "✓ Dependencies installed"

# Create .env file if it doesn't exist
echo ""
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✓ .env file created"
    echo ""
    echo "⚠️  IMPORTANT: Please edit .env and add your API keys:"
    echo "   - OPENAI_API_KEY (required)"
    echo "   - REDDIT credentials (optional)"
    echo "   - AMADEUS credentials (optional)"
else
    echo "⚠ .env file already exists (not overwriting)"
fi

# Check if OpenAI API key is set
echo ""
if grep -q "your_openai_api_key_here" .env 2>/dev/null; then
    echo "⚠️  OpenAI API key not configured!"
    echo "   Please edit .env and add your OPENAI_API_KEY"
else
    echo "✓ OpenAI API key appears to be configured"
fi

echo ""
echo "======================================"
echo "✓ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your API keys"
echo "2. Activate virtual environment: source venv/bin/activate"
echo "3. Run the agent: python trip_agent.py"
echo "4. Or try examples: python example_usage.py"
echo ""
echo "For more information, see README.md"
echo ""
