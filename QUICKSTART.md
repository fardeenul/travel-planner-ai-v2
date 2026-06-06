# 🚀 Quick Start Guide - AI Travel Planner MVP

Get up and running in 5 minutes!

## ⚡ Fast Setup

### 1. Run Setup Script

```bash
cd "/Users/mohammedfardeenulislam/Library/CloudStorage/OneDrive-GeorgiaInstituteofTechnology/PROJECTS/TRAVEL PLANNER OPENAI"
./setup_mvp.sh
```

This script will:
- ✅ Check Python 3.8+ and ffmpeg
- ✅ Create virtual environment
- ✅ Install all dependencies
- ✅ Download spaCy model
- ✅ Create project directories
- ✅ Generate .env configuration file

### 2. Get API Keys

#### Google Gemini Pro (Required - FREE)
1. Visit: https://makersuite.google.com/app/apikey
2. Click "Create API Key"
3. Copy the key
4. Add to `.env`:
   ```
   GOOGLE_AI_API_KEY=your_key_here
   ```

#### Google Cloud (Required for video processing)
1. Go to: https://console.cloud.google.com/
2. Create new project
3. Enable APIs:
   - Cloud Speech-to-Text API
   - Cloud Vision API
4. Create Service Account → Download JSON key
5. Add to `.env`:
   ```
   GOOGLE_APPLICATION_CREDENTIALS=/path/to/credentials.json
   ```

**Free Tier Limits:**
- Gemini Pro: 60 requests/minute (plenty for MVP!)
- Speech-to-Text: $0.024/minute (first 60 min/month free)
- Vision API: $1.50/1000 images (first 1000/month free)

### 3. Run the App

```bash
# Activate virtual environment
source venv/bin/activate

# Start the server
python app.py
```

Open: http://localhost:5000

## 🎯 Quick Test

### Test with Sample Workflow

1. **Find a public Instagram Reel about travel**
   - Example: Search "travel reels" on Instagram
   - Copy the URL (must be public)

2. **Paste URL in the app**
   - Set duration: 5 days
   - Budget: Medium
   - Style: Balanced

3. **Generate Itinerary**
   - Processing takes 30-60 seconds
   - You'll see:
     - Extracted destinations
     - Detected activities
     - Day-by-day itinerary
     - Budget breakdown
     - Practical tips

## 🐛 Common Issues & Fixes

### "Module not found" Error
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements_mvp.txt
```

### "ffmpeg not found"
```bash
# macOS
brew install ffmpeg

# Ubuntu/Linux
sudo apt install ffmpeg
```

### "spaCy model not found"
```bash
python -m spacy download en_core_web_sm
```

### "Instagram download failed"
- Ensure the Reel is **public** (private accounts won't work)
- Try a different Reel URL
- Check your internet connection

### "Google API error"
- Verify API key in `.env`
- Check Google Cloud credentials path
- Ensure APIs are enabled in Google Cloud Console

## 📊 What Gets Processed?

When you submit an Instagram Reel, the system:

1. **Downloads** the video
2. **Extracts audio** → Transcribes with Google Speech-to-Text
3. **Extracts frames** → Analyzes with Google Vision AI
4. **Identifies**:
   - Destinations (Paris, Bali, Tokyo, etc.)
   - Activities (hiking, dining, museums, etc.)
   - Travel mood (adventure, relaxation, luxury, etc.)
5. **Generates** personalized itinerary with Gemini Pro

## 🎨 Customization Options

### Disable Video Processing (Caption Only Mode)

In `.env`:
```
ENABLE_VIDEO_PROCESSING=false
```

This will use only the Instagram caption for itinerary generation (no API costs!).

### Adjust Processing Parameters

```
MAX_VIDEO_DURATION=600      # Max 10 minutes
FRAME_EXTRACTION_INTERVAL=3 # Frame every 3 seconds
MAX_FRAMES_PER_VIDEO=15     # Limit API calls
```

### Enable Reddit Integration

In `.env`:
```
ENABLE_REDDIT_INTEGRATION=true
REDDIT_CLIENT_ID=your_id
REDDIT_CLIENT_SECRET=your_secret
```

Get Reddit credentials: https://www.reddit.com/prefs/apps

## 💡 Pro Tips

### 1. Cost Optimization
- Use `MAX_FRAMES_PER_VIDEO=10` to reduce Vision API costs
- Enable caching to avoid reprocessing same URLs
- Test with caption-only mode first (free!)

### 2. Best Results
- Use travel Reels with clear narration
- Reels that mention specific destinations work best
- Longer Reels (30-60 seconds) provide more context

### 3. Development Workflow
```bash
# Terminal 1: Run app
python app.py

# Terminal 2: Watch logs
tail -f app.log

# Terminal 3: Test components
python -m mvp.gemini_itinerary
```

## 📚 Next Steps

### Explore the Codebase
```
mvp/
├── reel_processor.py     # Main orchestration
├── gemini_itinerary.py   # AI generation
├── audio_processor.py    # Speech-to-text
├── vision_processor.py   # Frame analysis
└── database.py           # Data storage
```

### Add Features
1. User authentication
2. Save/share itineraries
3. Affiliate link integration
4. Premium features

### Deploy
```bash
# Install gunicorn
pip install gunicorn

# Run production server
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## 🎓 Learn More

- **Full Documentation**: `README_MVP.md`
- **Product Requirements**: `Clone of Layla AI/Product Requirements Document (PRD).md`
- **Development Guide**: `Clone of Layla AI/Refined Cursor Prompting Guide.md`

## 🤝 Need Help?

1. Check `README_MVP.md` troubleshooting section
2. Enable debug mode in `.env`: `FLASK_DEBUG=true`
3. Review error logs in console
4. Test individual components:
   ```bash
   python -m mvp.audio_processor
   python -m mvp.vision_processor
   python -m mvp.entity_extractor
   ```

## ✅ Success Checklist

- [ ] Python 3.8+ installed
- [ ] ffmpeg installed
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] spaCy model downloaded
- [ ] Google Gemini API key configured
- [ ] Google Cloud credentials configured (optional)
- [ ] `.env` file configured
- [ ] App runs without errors
- [ ] Successfully generated first itinerary

Once all checked, you're ready to go! 🎉

---

**Happy building! Transform travel inspiration into reality, one Reel at a time.** ✈️🌍
