
# 🌍 AI Travel Planner MVP - Instagram-Integrated Travel Itinerary Generator

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-3.0+-green.svg)](https://flask.palletsprojects.com/)
[![Google Gemini](https://img.shields.io/badge/Gemini-Pro-orange.svg)](https://ai.google.dev/)

Transform Instagram Reels into personalized travel itineraries using AI! This MVP processes Instagram travel content using Google Cloud AI services and generates comprehensive day-by-day travel plans with Google Gemini Pro.

## ✨ Key Features

### Core Differentiator: Instagram Reel Video Processing
- **Audio Transcription**: Extract spoken content using Google Cloud Speech-to-Text
- **Visual Analysis**: Identify landmarks, activities, and locations using Google Cloud Vision AI
- **Travel Entities**: Extract destinations, activities, and travel preferences using spaCy NLP
- **Mood Detection**: Analyze travel sentiment to match itinerary style
- **AI Itinerary Generation**: Create personalized day-by-day plans with Google Gemini Pro

### Additional Features
- Reddit community insights integration
- Budget-aware recommendations
- Multi-day itinerary planning
- Real-time booking suggestions (ready for affiliate integration)
- Mobile-first responsive web interface

## 🎯 Product Vision (from PRD)

This product aims to:
1. Transform passive travel inspiration into actionable plans
2. Achieve $1M revenue through affiliate partnerships
3. Provide authentic community-driven recommendations
4. Offer seamless booking experiences

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| **AI/LLM** | Google Gemini Pro | Itinerary generation |
| **Speech-to-Text** | Google Cloud STT | Audio transcription |
| **Computer Vision** | Google Cloud Vision AI | Frame analysis |
| **NLP** | spaCy | Entity extraction |
| **Sentiment** | Hugging Face Transformers | Mood detection |
| **Backend** | Flask | Web application |
| **Database** | SQLite | Data persistence |
| **Frontend** | HTML/CSS/JavaScript | User interface |
| **Video Processing** | OpenCV, ffmpeg | Frame extraction |

## 📋 Prerequisites

### Required
- Python 3.8 or higher
- ffmpeg (for audio extraction)
- Google AI Studio API key (Gemini Pro)
- Google Cloud credentials (for Speech-to-Text and Vision AI)

### Optional
- Reddit API credentials (for community insights)
- Affiliate API keys (for monetization)

## 🚀 Quick Start

### 1. Clone and Setup

```bash
# Navigate to project directory
cd "TRAVEL PLANNER OPENAI"

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# macOS/Linux:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements_mvp.txt

# Download spaCy model
python -m spacy download en_core_web_sm
```

### 2. Install ffmpeg

```bash
# macOS:
brew install ffmpeg

# Ubuntu/Debian:
sudo apt install ffmpeg

# Windows:
# Download from https://ffmpeg.org/download.html
```

### 3. Configure API Keys

Create a `.env` file in the project root:

```env
# Required: Google Gemini Pro
GOOGLE_AI_API_KEY=your_google_ai_studio_api_key

# Required: Google Cloud credentials path
GOOGLE_APPLICATION_CREDENTIALS=path/to/google-cloud-credentials.json

# Optional: Reddit
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret

# Optional: Feature flags
ENABLE_VIDEO_PROCESSING=true
ENABLE_REDDIT_INTEGRATION=true
```

### 4. Get API Keys

#### Google Gemini Pro (Required)
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Copy to `.env` as `GOOGLE_AI_API_KEY`

#### Google Cloud Services (Required for video processing)
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable APIs:
   - Cloud Speech-to-Text API
   - Cloud Vision API
4. Create service account credentials
5. Download JSON key file
6. Set path in `.env` as `GOOGLE_APPLICATION_CREDENTIALS`

#### Reddit API (Optional)
1. Go to https://www.reddit.com/prefs/apps
2. Create an app (script type)
3. Copy client ID and secret to `.env`

### 5. Run the Application

```bash
# Activate virtual environment first
source venv/bin/activate  # macOS/Linux

# Run Flask app
python app.py
```

Open your browser to: http://localhost:5000

## 📖 Usage Guide

### Web Interface

1. **Enter Instagram Reel URL**: Paste a link to any Instagram Reel about travel
2. **Set Preferences**:
   - Trip Duration: 3-14 days
   - Budget Level: Budget / Medium / Luxury
   - Travel Style: Adventure / Relaxation / Cultural / Balanced
   - Number of Travelers: Solo / Couple / Group
3. **Generate**: Click "Generate Travel Plan"
4. **Review**: Get a comprehensive itinerary with:
   - Day-by-day activities
   - Budget breakdown
   - Practical tips
   - Booking recommendations

### Programmatic Usage

```python
from mvp.reel_processor import ReelProcessor
from mvp.config_mvp import ConfigMVP

# Initialize
config = ConfigMVP()
processor = ReelProcessor(config)

# Process a reel
result = processor.process_reel(
    reel_url="https://instagram.com/reel/ABC123/",
    user_preferences={
        'duration_days': 5,
        'budget': 'medium',
        'travel_style': 'adventure',
        'travelers': 2
    }
)

if result['success']:
    print(f"Destination: {result['destination']}")
    print(f"Itinerary: {result['itinerary']}")
```

## 🏗️ Project Structure

```
TRAVEL PLANNER OPENAI/
├── app.py                      # Main Flask application
├── requirements_mvp.txt        # MVP dependencies
├── README_MVP.md              # This file
│
├── mvp/                       # Core MVP modules
│   ├── __init__.py
│   ├── config_mvp.py         # Configuration management
│   ├── database.py           # SQLite database
│   ├── reel_processor.py     # Main orchestration
│   ├── audio_processor.py    # Speech-to-Text
│   ├── vision_processor.py   # Computer Vision
│   ├── entity_extractor.py   # NLP entity extraction
│   ├── sentiment_analyzer.py # Mood detection
│   └── gemini_itinerary.py   # Gemini Pro integration
│
├── templates/                 # Web interface
│   └── index.html            # Main UI
│
├── tools/                     # Additional tools
│   ├── instagram_tool.py     # Instagram utilities
│   ├── reddit_tool.py        # Reddit scraping
│   └── booking_tool.py       # Affiliate APIs
│
├── data/                      # Database storage
├── uploads/                   # Temporary video storage
└── temp/                      # Processing temporary files
```

## 🔧 Configuration Options

### Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `GOOGLE_AI_API_KEY` | ✅ Yes | - | Gemini Pro API key |
| `GOOGLE_APPLICATION_CREDENTIALS` | ✅ Yes* | - | Google Cloud credentials path |
| `REDDIT_CLIENT_ID` | ⭕ Optional | - | Reddit API client ID |
| `REDDIT_CLIENT_SECRET` | ⭕ Optional | - | Reddit API secret |
| `ENABLE_VIDEO_PROCESSING` | ⭕ Optional | true | Enable video analysis |
| `ENABLE_REDDIT_INTEGRATION` | ⭕ Optional | true | Enable Reddit insights |
| `MAX_VIDEO_DURATION` | ⭕ Optional | 600 | Max video length (seconds) |
| `FRAME_EXTRACTION_INTERVAL` | ⭕ Optional | 3 | Extract frame every N seconds |
| `MAX_FRAMES_PER_VIDEO` | ⭕ Optional | 15 | Limit frames for API costs |

\* Required only if `ENABLE_VIDEO_PROCESSING=true`

## 🎨 Features in Detail

### 1. Instagram Reel Processing

The system downloads and analyzes Instagram Reels through multiple stages:

```python
# Stage 1: Download video
video = download_reel(reel_url)

# Stage 2: Extract audio and transcribe
transcript = audio_processor.transcribe_video(video)

# Stage 3: Extract frames and analyze
frames = vision_processor.extract_frames(video)
analysis = vision_processor.analyze_frames(frames)

# Stage 4: Extract entities
entities = entity_extractor.extract_entities(transcript + analysis)

# Stage 5: Analyze sentiment
mood = sentiment_analyzer.analyze_travel_mood(content)

# Stage 6: Generate itinerary
itinerary = gemini_generator.generate_itinerary(insights, preferences)
```

### 2. Reddit Integration

Scrapes travel communities for authentic recommendations:

```python
from tools.reddit_tool import RedditScraper

scraper = RedditScraper()
recommendations = scraper.search_destination("Bali", limit=10)
itineraries = scraper.get_itinerary_posts("Tokyo", limit=5)
```

### 3. Booking API Integration (Ready for Monetization)

```python
from tools.booking_tool import BookingAPIHandler

booking = BookingAPIHandler()
flights = booking.search_flights("JFK", "CDG", "2024-06-01")
hotels = booking.search_hotels("PAR", "2024-06-01", "2024-06-05")
```

## 💰 Monetization Strategy (from PRD)

### Revenue Streams

1. **Affiliate Commissions** (Primary)
   - Flight bookings: Skyscanner, Kayak
   - Hotels: Booking.com, Expedia
   - Activities: Viator, GetYourGuide
   - Target: 70% of revenue

2. **Premium Subscriptions** (Secondary)
   - Ad-free experience
   - Advanced personalization
   - Collaborative planning
   - Priority support
   - Target: 30% of revenue

### Implementation Status

- ✅ Booking API integration framework ready
- ✅ Affiliate link structure in place
- ⏳ Actual affiliate partnerships pending
- ⏳ Premium tier features in development

## 📊 Performance Optimization

### API Cost Management

The MVP includes several cost optimization strategies:

1. **Frame Limiting**: Max 15 frames per video
2. **Caching**: Avoid reprocessing same URLs
3. **Batch Processing**: Group API calls
4. **Fallback Options**: Graceful degradation without APIs

### Example Cost Analysis

For a 60-second Instagram Reel:
- Speech-to-Text: ~$0.024 (60 seconds)
- Vision AI: ~$1.50 (15 frames)
- Gemini Pro: ~$0.001 (within free tier)
- **Total per reel: ~$1.52**

With 1000 users/month processing 2 reels each:
- **Monthly API costs: ~$3,040**

## 🧪 Testing

### Run Basic Tests

```bash
# Test individual components
python -m mvp.audio_processor
python -m mvp.vision_processor
python -m mvp.entity_extractor
python -m mvp.sentiment_analyzer
python -m mvp.gemini_itinerary
```

### Test Full Pipeline

```python
# Test with sample reel
python mvp/reel_processor.py
```

## 🐛 Troubleshooting

### Common Issues

**1. "ffmpeg not found"**
```bash
# Install ffmpeg (see installation section)
brew install ffmpeg  # macOS
```

**2. "spaCy model not found"**
```bash
python -m spacy download en_core_web_sm
```

**3. "Google Cloud credentials not found"**
```bash
# Verify path in .env
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/credentials.json"
```

**4. "Instagram download failed"**
- Check if the Reel is public
- Verify the URL format
- Try a different Reel
- Note: Private accounts won't work

**5. "Gemini API quota exceeded"**
- Check your API limits at Google AI Studio
- Free tier: 60 requests/minute
- Consider upgrading if needed

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production (Example with Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements_mvp.txt .
RUN apt-get update && apt-get install -y ffmpeg
RUN pip install -r requirements_mvp.txt
COPY . .
CMD ["python", "app.py"]
```

## 📈 Roadmap

### Phase 1: MVP (Current)
- ✅ Instagram Reel processing
- ✅ Google Gemini Pro integration
- ✅ Basic web interface
- ✅ SQLite database

### Phase 2: Enhancement
- ⏳ User authentication
- ⏳ Save/share itineraries
- ⏳ Mobile app (React Native)
- ⏳ Advanced personalization

### Phase 3: Monetization
- ⏳ Affiliate partnerships
- ⏳ Premium subscriptions
- ⏳ Direct booking integration
- ⏳ Payment processing

### Phase 4: Scale
- ⏳ Multi-language support
- ⏳ Community features
- ⏳ Real-time travel updates
- ⏳ Human travel agent option

## 🤝 Contributing

This is currently an MVP project. For collaboration opportunities:

1. Review the PRD in `Clone of Layla AI/` directory
2. Check the development guide
3. Test the system thoroughly
4. Document any issues or improvements

## 📝 License

This project is for educational and portfolio purposes.

## 🙏 Acknowledgments

Built with:
- [Google Gemini Pro](https://ai.google.dev/) - AI itinerary generation
- [Google Cloud AI](https://cloud.google.com/products/ai) - Speech & Vision processing
- [spaCy](https://spacy.io/) - NLP entity extraction
- [Hugging Face](https://huggingface.co/) - Sentiment analysis
- [Flask](https://flask.palletsprojects.com/) - Web framework
- [Instaloader](https://instaloader.github.io/) - Instagram content access

## 📞 Support & Contact

For issues or questions:
1. Check the troubleshooting section above
2. Review the PRD documentation
3. Enable `DEBUG_MODE=true` in `.env` for detailed logs

---

**Made with ❤️ for travelers worldwide**

*Transform inspiration into adventure, one Reel at a time* ✈️🌎

