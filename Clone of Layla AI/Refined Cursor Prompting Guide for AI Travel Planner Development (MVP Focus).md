# Refined Cursor Prompting Guide for AI Travel Planner Development (MVP Focus)

This refined guide provides detailed prompts for Cursor to assist in the step-by-step development of the Instagram-integrated AI Travel Planner, optimized for MVP development with **Google AI (Gemini Pro)** and **SQLite** database. We prioritize the **Video Processing Module (Instagram Reels)** as the core differentiator.

## Technology Stack (MVP-Optimized)

*   **AI Services:** Google AI (Gemini Pro) - Generous free tier, competitive performance
*   **Database:** SQLite - File-based, no server setup required
*   **Backend:** Python with Flask
*   **Frontend:** HTML/CSS/JavaScript (simple and fast)
*   **Computer Vision:** Google Cloud Vision AI
*   **Speech-to-Text:** Google Cloud Speech-to-Text
*   **NLP:** spaCy and Hugging Face Transformers

## Phase 1: Instagram Reel Processing Module (Core Differentiator)

### 1.1 Basic Flask Application with Instagram Reel URL Input

**Objective:** Create the foundation web application that accepts Instagram Reel URLs.

**Cursor Prompt:**

```
As an expert Python/Flask developer, create a simple MVP web application for an AI travel planner.

**Requirements:**
1. **Flask Backend (`app.py`):**
   - Create a Flask application with a single route (`/`) handling GET and POST requests
   - For POST requests, receive an Instagram Reel URL from a form
   - Print the received URL to console for now (no processing yet)
   - Include basic error handling for empty URLs

2. **HTML Frontend (`templates/index.html`):**
   - Clean, mobile-first design
   - Title: "AI Travel Planner - Turn Instagram Reels into Travel Plans"
   - Form with:
     * Text input for Instagram Reel URL (placeholder: "Paste your Instagram Reel URL here...")
     * Submit button labeled "Generate Itinerary"
   - Basic responsive CSS styling (inline or in <style> block)
   - Loading state indication when form is submitted

3. **Project Structure:**
   ```
   ai_travel_planner/
   ├── app.py
   ├── templates/
   │   └── index.html
   └── requirements.txt
   ```

4. **Requirements file:** Include Flask and other basic dependencies

Provide complete code, file structure, and instructions to run the application.
```

---

### 1.2 Google Cloud Speech-to-Text Integration

**Objective:** Implement audio transcription from video files using Google Cloud STT.

**Cursor Prompt:**

```
As an expert Python developer specializing in Google Cloud AI services, implement Speech-to-Text functionality for the AI travel planner.

**Requirements:**
1. **Function:** Create `transcribe_audio_from_video(video_path)` that:
   - Extracts audio from video using ffmpeg (provide installation instructions)
   - Uses Google Cloud Speech-to-Text API for transcription
   - Handles long-running audio recognition for videos up to 10 minutes
   - Returns transcribed text as string

2. **Setup Instructions:**
   - How to install Google Cloud SDK and set up authentication
   - Environment variable setup for `GOOGLE_APPLICATION_CREDENTIALS`
   - Required Python packages (`google-cloud-speech`, `ffmpeg-python`)

3. **Error Handling:**
   - Handle audio extraction failures
   - Handle API rate limits and errors
   - Fallback for unsupported audio formats

4. **Example Usage:**
   - Demonstrate with a sample video file
   - Show expected output format

**Technology:** Google Cloud Speech-to-Text API, ffmpeg for audio extraction
**File:** Create `audio_processor.py`

Provide complete implementation with setup instructions and example usage.
```

---

### 1.3 Google Cloud Vision AI Integration

**Objective:** Analyze video frames to identify travel-related content using Google Cloud Vision AI.

**Cursor Prompt:**

```
As an expert Python developer specializing in Google Cloud Vision AI, implement image analysis functionality for extracting travel insights from Instagram Reel frames.

**Requirements:**
1. **Function:** Create `analyze_video_frames_for_travel(video_path)` that:
   - Extracts key frames from video (every 2-3 seconds)
   - Uses Google Cloud Vision AI to detect:
     * Landmarks (famous places, monuments)
     * Labels (activities like "hiking", "beach", "restaurant")
     * Text detection (signs, menus, location names)
     * Web entities (related places/businesses)
   - Combines insights from all frames into a comprehensive analysis

2. **Setup Instructions:**
   - Google Cloud Vision API setup and authentication
   - Required packages (`google-cloud-vision`, `opencv-python`)

3. **Output Format:**
   - Structured dictionary with detected landmarks, activities, and locations
   - Confidence scores for each detection
   - Aggregated insights across all frames

4. **Optimization for MVP:**
   - Limit to 10-15 frames per video to manage API costs
   - Focus on high-confidence detections only
   - Cache results to avoid re-processing

**Technology:** Google Cloud Vision AI, OpenCV for frame extraction
**File:** Create `vision_processor.py`

Provide complete implementation with cost-optimization strategies for MVP.
```

---

### 1.4 Named Entity Recognition with spaCy

**Objective:** Extract travel-related entities from transcribed text and visual text.

**Cursor Prompt:**

```
As an expert Python NLP developer, implement Named Entity Recognition specifically optimized for travel content extraction.

**Requirements:**
1. **Function:** Create `extract_travel_entities(text)` that:
   - Uses spaCy's English model (`en_core_web_sm`)
   - Identifies travel-specific entities:
     * Locations (cities, countries, landmarks, addresses)
     * Organizations (airlines, hotels, restaurants)
     * Activities and attractions
     * Transportation methods
   - Filters out irrelevant entities to focus on travel content

2. **Custom Entity Patterns:**
   - Add custom patterns for common travel terms not caught by default NER
   - Handle travel-specific abbreviations (NYC, LA, etc.)
   - Recognize activity keywords ("hiking", "sightseeing", "food tour")

3. **Entity Categorization:**
   - Categorize entities by type: destination, activity, accommodation, transport
   - Assign confidence scores
   - Remove duplicates and normalize similar entities

4. **Integration Ready:**
   - Design to work with both STT output and Vision API text detection
   - Return structured data compatible with itinerary generation

**Technology:** spaCy, custom pattern matching
**File:** Create `entity_extractor.py`

Provide implementation with travel-specific optimizations and example outputs.
```

---

### 1.5 Sentiment Analysis for Travel Mood

**Objective:** Determine the travel mood/vibe from the Reel content to inform itinerary style.

**Cursor Prompt:**

```
As an expert Python NLP developer, implement sentiment analysis specifically for travel content to determine trip mood and style preferences.

**Requirements:**
1. **Function:** Create `analyze_travel_sentiment(text)` that:
   - Uses Hugging Face Transformers with a suitable model
   - Goes beyond basic positive/negative to detect travel moods:
     * Adventure/excitement
     * Relaxation/leisure
     * Cultural/educational
     * Luxury/indulgent
     * Budget/backpacking
   - Analyzes both explicit sentiment and implicit travel preferences

2. **Multi-aspect Analysis:**
   - Overall sentiment (positive, negative, neutral)
   - Activity preference (active vs. relaxed)
   - Budget indication (luxury vs. budget keywords)
   - Travel style (solo, group, family, romantic)

3. **Output Format:**
   - Structured sentiment scores for different aspects
   - Travel style recommendations based on sentiment
   - Confidence scores for each classification

4. **MVP Optimization:**
   - Use lightweight, fast models suitable for real-time processing
   - Provide fallback to basic sentiment if specialized models unavailable

**Technology:** Hugging Face Transformers, custom travel sentiment classification
**File:** Create `sentiment_analyzer.py`

Provide implementation with travel-specific sentiment categories and examples.
```

---

### 1.6 Google Gemini Pro Integration for Itinerary Generation

**Objective:** Integrate Google Gemini Pro to generate personalized travel itineraries based on extracted insights.

**Cursor Prompt:**

```
As an expert Python developer specializing in Google AI services, implement itinerary generation using Google Gemini Pro API.

**Requirements:**
1. **Function:** Create `generate_itinerary_with_gemini(extracted_data, user_preferences)` that:
   - Takes extracted insights from video processing (locations, activities, sentiment)
   - Incorporates user preferences (duration, budget, travel style)
   - Uses Google Gemini Pro to generate detailed day-by-day itinerary
   - Returns structured itinerary with activities, timing, and recommendations

2. **Prompt Engineering:**
   - Craft sophisticated prompts that incorporate:
     * Extracted locations and activities from Instagram Reel
     * Detected travel mood and style preferences
     * User-specified constraints (dates, budget, group size)
     * Request for specific format (day-by-day with times)

3. **Setup Instructions:**
   - Google AI Studio API key setup
   - Required packages (`google-generativeai`)
   - Environment variable configuration

4. **Output Formatting:**
   - Structured JSON response with itinerary details
   - Include placeholder spots for affiliate links
   - Format suitable for web display

5. **Error Handling:**
   - Handle API rate limits and errors
   - Fallback responses for failed generations
   - Input validation for extracted data

**Technology:** Google Gemini Pro API
**File:** Create `itinerary_generator.py`

Provide complete implementation with robust prompt engineering and error handling.
```

---

### 1.7 SQLite Database Setup for MVP

**Objective:** Set up a simple SQLite database to store user data and generated itineraries.

**Cursor Prompt:**

```
As an expert Python developer, create a simple SQLite database setup for the AI travel planner MVP.

**Requirements:**
1. **Database Schema:** Create tables for:
   - `users`: user_id, email, created_at
   - `itineraries`: itinerary_id, user_id, reel_url, destination, duration_days, generated_content, created_at
   - `extracted_insights`: insight_id, itinerary_id, source_type, extracted_data (JSON), created_at
   - `user_sessions`: session_id, user_id, reel_url, processing_status, created_at

2. **Database Manager:** Create `database.py` with:
   - Database initialization function
   - CRUD operations for each table
   - Connection management with proper closing
   - Migration support for schema updates

3. **Integration Functions:**
   - `save_itinerary(user_id, reel_url, itinerary_data)`
   - `get_user_itineraries(user_id)`
   - `save_extracted_insights(itinerary_id, insights)`

4. **MVP Optimizations:**
   - Single file database (no server setup required)
   - Automatic database creation on first run
   - Simple backup/restore functionality
   - Basic indexing for performance

**Technology:** SQLite3, Python sqlite3 module
**File:** Create `database.py`

Provide complete database setup with initialization scripts and example usage.
```

---

### 1.8 Integration and Main Processing Pipeline

**Objective:** Combine all components into a cohesive processing pipeline.

**Cursor Prompt:**

```
As an expert Python developer, create the main processing pipeline that integrates all components of the Instagram Reel processing system.

**Requirements:**
1. **Main Processor:** Create `reel_processor.py` with:
   - `process_instagram_reel(reel_url, user_preferences)` function
   - Orchestrates the entire pipeline:
     * Download video from Instagram URL (if possible) or handle user upload
     * Extract audio and transcribe with Google STT
     * Extract frames and analyze with Google Vision
     * Perform NER and sentiment analysis
     * Generate itinerary with Google Gemini Pro
     * Save results to SQLite database

2. **Flask Route Integration:**
   - Update `app.py` to use the main processor
   - Add progress tracking for long-running processes
   - Implement basic caching to avoid reprocessing same URLs
   - Add error handling and user feedback

3. **User Interface Updates:**
   - Add loading states and progress indicators
   - Display generated itinerary in a clean, readable format
   - Include basic sharing functionality
   - Add form for user preferences (duration, budget, style)

4. **MVP Features:**
   - Process one Reel at a time
   - Basic error recovery
   - Simple result display
   - Local file storage for uploaded videos

**Technology:** Integration of all previous components
**Files:** Update `app.py`, create `reel_processor.py`

Provide complete integration with proper error handling and user experience considerations.
```

---

## Next Steps After Instagram Reel Processing

Once the core Instagram Reel processing is working, you can expand with:

1. **Reddit Integration** - Add community insights to enrich itineraries
2. **Affiliate Links** - Integrate booking APIs for monetization
3. **User Accounts** - Add authentication and saved itineraries
4. **Mobile Optimization** - Enhance mobile experience
5. **Deployment** - Deploy to cloud platform for public access

This refined guide focuses on getting your core differentiator (Instagram Reel processing) working quickly with MVP-friendly technologies. Each prompt is designed to be actionable and includes specific setup instructions optimized for rapid development.

