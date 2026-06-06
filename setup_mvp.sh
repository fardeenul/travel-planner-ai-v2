#!/bin/bash

# AI Travel Planner MVP - Setup Script
# Automated setup for the Instagram-integrated travel planner

echo "🌍 AI Travel Planner MVP - Setup Script"
echo "========================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python version
echo "📋 Checking prerequisites..."
python_version=$(python3 --version 2>&1 | grep -oP '\d+\.\d+' | head -1)
required_version="3.8"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" = "$required_version" ]; then 
    echo -e "${GREEN}✓${NC} Python $python_version found"
else
    echo -e "${RED}✗${NC} Python 3.8+ required. Found: $python_version"
    exit 1
fi

# Check ffmpeg
echo ""
echo "🎬 Checking ffmpeg..."
if command -v ffmpeg &> /dev/null; then
    echo -e "${GREEN}✓${NC} ffmpeg is installed"
else
    echo -e "${YELLOW}⚠${NC} ffmpeg not found"
    echo ""
    echo "Please install ffmpeg:"
    echo "  macOS:        brew install ffmpeg"
    echo "  Ubuntu:       sudo apt install ffmpeg"
    echo "  Windows:      Download from https://ffmpeg.org/download.html"
    echo ""
    read -p "Continue without ffmpeg? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Create virtual environment
echo ""
echo "🐍 Setting up Python virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo -e "${GREEN}✓${NC} Virtual environment created"
else
    echo -e "${YELLOW}⚠${NC} Virtual environment already exists"
fi

# Activate virtual environment
echo ""
echo "🔄 Activating virtual environment..."
source venv/bin/activate
echo -e "${GREEN}✓${NC} Virtual environment activated"

# Upgrade pip
echo ""
echo "📦 Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
echo -e "${GREEN}✓${NC} Pip upgraded"

# Install dependencies
echo ""
echo "📚 Installing dependencies (this may take a few minutes)..."
echo "   Installing core packages..."
pip install flask flask-cors python-dotenv pydantic validators > /dev/null 2>&1

echo "   Installing Google AI packages..."
pip install google-generativeai google-cloud-speech google-cloud-vision > /dev/null 2>&1

echo "   Installing video/image processing..."
pip install opencv-python ffmpeg-python Pillow > /dev/null 2>&1

echo "   Installing NLP packages..."
pip install spacy transformers torch sentencepiece > /dev/null 2>&1

echo "   Installing web scraping tools..."
pip install praw beautifulsoup4 requests instaloader > /dev/null 2>&1

echo "   Installing data processing..."
pip install pandas numpy > /dev/null 2>&1

echo -e "${GREEN}✓${NC} All dependencies installed"

# Download spaCy model
echo ""
echo "🧠 Downloading spaCy language model..."
python -m spacy download en_core_web_sm > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓${NC} spaCy model downloaded"
else
    echo -e "${YELLOW}⚠${NC} spaCy model download failed (you can try manually: python -m spacy download en_core_web_sm)"
fi

# Create necessary directories
echo ""
echo "📁 Creating project directories..."
mkdir -p data uploads temp
echo -e "${GREEN}✓${NC} Directories created"

# Create .env file if it doesn't exist
echo ""
if [ ! -f ".env" ]; then
    echo "⚙️  Creating .env configuration file..."
    cat > .env << 'EOF'
# Google AI Services (Required for MVP)
GOOGLE_APPLICATION_CREDENTIALS=
GOOGLE_AI_API_KEY=

# Reddit API (Optional)
REDDIT_CLIENT_ID=
REDDIT_CLIENT_SECRET=
REDDIT_USER_AGENT=TravelPlannerMVP/1.0

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=true
SECRET_KEY=change-this-secret-key-in-production

# Database
DATABASE_PATH=data/travel_planner.db

# Processing Configuration
MAX_VIDEO_DURATION=600
FRAME_EXTRACTION_INTERVAL=3
MAX_FRAMES_PER_VIDEO=15

# Feature Flags
ENABLE_VIDEO_PROCESSING=true
ENABLE_REDDIT_INTEGRATION=true
ENABLE_AFFILIATE_LINKS=false
EOF
    echo -e "${GREEN}✓${NC} .env file created"
else
    echo -e "${YELLOW}⚠${NC} .env file already exists (not overwriting)"
fi

# Check API keys
echo ""
echo "🔑 Checking API key configuration..."
if grep -q "GOOGLE_AI_API_KEY=$" .env 2>/dev/null || grep -q "GOOGLE_AI_API_KEY=\"\"" .env 2>/dev/null; then
    echo -e "${YELLOW}⚠${NC} Google AI API key not configured"
    echo ""
    echo "  You need to add your API keys to .env:"
    echo "  1. GOOGLE_AI_API_KEY - Get from: https://makersuite.google.com/app/apikey"
    echo "  2. GOOGLE_APPLICATION_CREDENTIALS - Path to Google Cloud credentials JSON"
    echo ""
else
    echo -e "${GREEN}✓${NC} API keys appear to be configured"
fi

# Run database initialization test
echo ""
echo "🗄️  Testing database setup..."
python -c "
from mvp.database import Database, init_database
from mvp.config_mvp import ConfigMVP
config = ConfigMVP()
db = Database(config.database_path)
init_database(db)
print('Database initialized successfully')
" 2>/dev/null

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓${NC} Database initialized"
else
    echo -e "${YELLOW}⚠${NC} Database initialization warning (may need API keys)"
fi

# Summary
echo ""
echo "========================================"
echo -e "${GREEN}✓ Setup Complete!${NC}"
echo "========================================"
echo ""
echo "📋 Next Steps:"
echo ""
echo "1. Configure API Keys:"
echo "   Edit .env and add your API keys"
echo "   - GOOGLE_AI_API_KEY (required)"
echo "   - GOOGLE_APPLICATION_CREDENTIALS (required for video processing)"
echo ""
echo "2. Activate virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "3. Run the application:"
echo "   python app.py"
echo ""
echo "4. Open in browser:"
echo "   http://localhost:5000"
echo ""
echo "📚 Documentation:"
echo "   - MVP Guide: README_MVP.md"
echo "   - Full PRD: Clone of Layla AI/"
echo ""
echo "💡 Tips:"
echo "   - Test with public Instagram Reels only"
echo "   - Video processing requires Google Cloud credentials"
echo "   - Reddit integration is optional but recommended"
echo ""
echo "Happy travels! ✈️🌎"
echo ""
