# 🚀 How to Run the AI Travel Planner

## Quick Answer: YES, It's a Website!

This is a **web application** that runs locally on your computer. Here's how to access it:

---

## ⚡ 3-Step Quick Start

### Step 1: Install Everything
```bash
cd "/Users/mohammedfardeenulislam/Library/CloudStorage/OneDrive-GeorgiaInstituteofTechnology/PROJECTS/TRAVEL PLANNER OPENAI"
./setup_mvp.sh
```

### Step 2: Get FREE API Key (5 minutes)
1. Visit: https://makersuite.google.com/app/apikey
2. Click "Create API Key"
3. Copy the key
4. Edit `.env` file:
   ```
   GOOGLE_AI_API_KEY=your_key_here
   ```

### Step 3: Start the Server
```bash
source venv/bin/activate
python app.py
```

### Step 4: Open Your Browser
Go to: **http://localhost:5000**

---

## 🎯 What You'll See

A beautiful website with:
- 🎨 Purple/blue gradient design
- 📝 Form to paste Instagram Reel URLs
- ⚙️ Options for trip duration, budget, style
- 🚀 "Generate Travel Plan" button
- 📋 AI-generated itinerary results

---

## 🧪 Test It Right Now

### Quick Test (No Instagram Required)
```bash
# Terminal 1: Start the server
cd "/Users/mohammedfardeenulislam/Library/CloudStorage/OneDrive-GeorgiaInstituteofTechnology/PROJECTS/TRAVEL PLANNER OPENAI"
source venv/bin/activate
python app.py
```

Then open: http://localhost:5000

---

## 📸 Screenshot Guide

### What You'll See When App is Running:

```
Terminal Output:
──────────────────────────────────────────
🌍 AI Travel Planner MVP
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Running on http://0.0.0.0:5000

Press CTRL+C to quit
──────────────────────────────────────────
```

### Browser View:
```
──────────────────────────────────────────
localhost:5000
──────────────────────────────────────────

    ✈️ AI Travel Planner
    Turn Instagram Reels into Travel Plans

┌──────────────────────────────────────┐
│ Instagram Reel URL *                 │
│ [                                  ] │
│                                      │
│ Trip Duration    Budget    Style    │
│ [5 Days ▼]      [Medium▼]  [Bal▼]  │
│                                      │
│ Number of Travelers                  │
│ [Couple ▼]                          │
│                                      │
│ ┌──────────────────────────────┐   │
│ │  Generate Travel Plan         │   │
│ └──────────────────────────────┘   │
└──────────────────────────────────────┘
```

---

## 🔍 Troubleshooting

### "Cannot connect to localhost:5000"
**Problem:** Server isn't running  
**Solution:** 
```bash
# Make sure you ran:
python app.py
# You should see "Running on http://127.0.0.1:5000"
```

### "Module not found" error
**Problem:** Dependencies not installed  
**Solution:**
```bash
./setup_mvp.sh
# OR manually:
source venv/bin/activate
pip install -r requirements_mvp.txt
```

### "API key not configured"
**Problem:** Missing Google Gemini API key  
**Solution:**
1. Get key: https://makersuite.google.com/app/apikey
2. Edit `.env` file
3. Add: `GOOGLE_AI_API_KEY=your_key`
4. Restart: `python app.py`

### Port 5000 already in use
**Solution:**
```bash
# Use a different port
PORT=8000 python app.py
# Then open: http://localhost:8000
```

---

## 📱 Accessing from Other Devices

### From Your Phone (Same WiFi Network)
1. Find your computer's IP address:
   ```bash
   # macOS/Linux
   ifconfig | grep "inet " | grep -v 127.0.0.1
   
   # You'll see something like: 192.168.1.100
   ```

2. On your phone's browser, go to:
   ```
   http://192.168.1.100:5000
   ```

### From Another Computer (Same Network)
Same steps as above - use your computer's local IP address.

---

## 🎬 Complete Demo Flow

### 1. **Start the Server**
```bash
cd "/Users/mohammedfardeenulislam/Library/CloudStorage/OneDrive-GeorgiaInstituteofTechnology/PROJECTS/TRAVEL PLANNER OPENAI"
source venv/bin/activate
python app.py
```

**You'll see:**
```
Starting AI Travel Planner MVP on port 5000
✓ Configuration loaded successfully
✓ Database initialized successfully
 * Running on http://127.0.0.1:5000
```

### 2. **Open Browser**
- Go to: http://localhost:5000
- You'll see the purple gradient website

### 3. **Paste Instagram Reel URL**
- Example: `https://www.instagram.com/reel/CyVZxYZPqAB/`
- (Must be a PUBLIC Instagram Reel about travel)

### 4. **Set Preferences**
- Duration: 5 days
- Budget: Medium
- Style: Adventure
- Travelers: Couple

### 5. **Click "Generate Travel Plan"**
- Loading spinner appears
- Processing takes 20-60 seconds
- Progress messages show

### 6. **See Results**
- Destination extracted
- Day-by-day itinerary
- Budget breakdown
- Travel tips
- Booking recommendations

---

## 🎨 Features You Can Test

### ✅ Works Now (With Just Gemini API Key)
- ✅ Instagram caption analysis
- ✅ AI itinerary generation
- ✅ Budget estimates
- ✅ Travel tips
- ✅ Booking recommendations

### 🎥 Requires Google Cloud Setup
- Video frame analysis
- Audio transcription
- Landmark detection
- (See README_MVP.md for setup)

---

## 💡 Pro Tips

### Tip 1: Start Simple
```bash
# Just get it running first with Gemini API key
# Video processing can be added later
```

### Tip 2: Test with Public Reels Only
```
✅ Works: Public Instagram travel reels
❌ Won't work: Private accounts, stories
```

### Tip 3: Watch the Terminal
```bash
# Keep an eye on the terminal where you ran 'python app.py'
# You'll see processing logs and any errors
```

### Tip 4: Enable Debug Mode
```bash
# In .env file:
FLASK_DEBUG=true

# This gives you detailed error messages
```

---

## 📊 What's Happening Behind the Scenes

When you click "Generate Travel Plan":

```
1. Download Instagram Reel (10s)
   ↓
2. Extract audio & transcribe (15s)
   ↓
3. Analyze video frames (20s)
   ↓
4. Extract travel entities (5s)
   ↓
5. Analyze mood & style (5s)
   ↓
6. Generate itinerary with AI (10s)
   ↓
7. Display results ✨
```

Total: ~60 seconds

---

## 🎯 Success Checklist

- [ ] Ran `./setup_mvp.sh` successfully
- [ ] Got Google Gemini API key
- [ ] Added key to `.env` file
- [ ] Ran `python app.py`
- [ ] Saw "Running on http://127.0.0.1:5000"
- [ ] Opened http://localhost:5000 in browser
- [ ] Saw the purple gradient website
- [ ] Successfully tested with an Instagram Reel

---

## 🆘 Still Having Issues?

### Check These Files:
1. **README_MVP.md** - Complete troubleshooting guide
2. **QUICKSTART.md** - Alternative setup methods
3. **PROJECT_SUMMARY.md** - Technical details

### Common Solutions:
```bash
# Reset everything and start fresh
rm -rf venv
./setup_mvp.sh

# Verify Python version
python3 --version  # Should be 3.8+

# Check if port is available
lsof -i :5000  # macOS/Linux
```

---

## 🎉 You're All Set!

Once you see this in your browser:
```
✈️ AI Travel Planner
Turn Instagram Reels into Personalized Travel Itineraries
```

**You're ready to go!** 🚀

Paste an Instagram Reel URL, hit Generate, and watch the AI magic happen!

---

**Questions? Check:**
- Full guide: `README_MVP.md`
- Quick start: `QUICKSTART.md`  
- Tech details: `PROJECT_SUMMARY.md`

**Happy travels!** ✈️🌍✨
