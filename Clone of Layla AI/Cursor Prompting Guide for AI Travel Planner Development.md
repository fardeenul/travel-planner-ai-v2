# Cursor Prompting Guide for AI Travel Planner Development

This guide provides detailed prompts for Cursor to assist in the step-by-step development of the Instagram-integrated AI Travel Planner, as outlined in the Product Requirements Document (PRD) and the detailed to-do list. We will begin with the **Video Processing Module (Instagram Reels)**, breaking down each functional requirement into actionable Cursor prompts.

## Phase 2: Technical Development - MVP

### 2.1 Core AI/NLP Development

#### 2.1.1 Video Processing Module (Instagram Reels)

This section focuses on enabling the system to process Instagram Reel content to extract relevant travel information. Due to Instagram's API limitations, the initial approach will rely on user-provided Reel URLs and subsequent AI analysis of the video content.

**Goal:** Implement the core functionalities for processing Instagram Reels, including user input, Speech-to-Text (STT), Computer Vision, Named Entity Recognition (NER), and sentiment analysis.

---

### **Prompting for User Input for Instagram Reel URLs**

**Objective:** Create a basic web interface component that allows users to input an Instagram Reel URL.

**Context for Cursor:**
*   **Project:** AI Travel Planner
*   **Module:** Video Processing Module (Instagram Reels)
*   **Component:** User Input Interface
*   **Technology Stack (Frontend - assumed for MVP):** Python with Flask for backend, HTML/CSS/JavaScript for a simple frontend. (If a specific frontend framework like React/Vue is preferred, please specify).
*   **Relevant PRD Requirement:** FR1.1: The system shall allow users to input an Instagram Reel URL.
*   **Relevant To-Do Item:** 2.5 Frontend Development (MVP) - Implement user input for Instagram Reel URLs.

**Cursor Prompt:**

```
As an expert Python/Flask and frontend developer, create a simple web application. 

1.  **Flask Backend:** Develop a Flask application (`app.py`) with a single route (`/`) that renders an HTML template. This route should handle both GET and POST requests. For POST requests, it should receive a URL from a form.
2.  **HTML Frontend:** Create an HTML template (`index.html`) that includes:
    *   A title: "AI Travel Planner - Instagram Reel Input"
    *   A form with a text input field for "Instagram Reel URL". The input field should have a placeholder like "Enter Instagram Reel URL here...".
    *   A submit button.
    *   The form should submit to the same Flask route (`/`) using the POST method.
3.  **Basic CSS (Optional but Recommended):** Add minimal inline CSS or a `<style>` block in `index.html` to make the input field and button visually clear and centered on the page.
4.  **Output:** When a URL is submitted, the Flask app should simply print the received URL to the console for now. Do not implement any video processing logic yet.

Provide all necessary code (app.py, index.html) and instructions on how to run the Flask application.
```

---

### **Prompting for Speech-to-Text (STT) Integration**

**Objective:** Integrate a Speech-to-Text (STT) service to transcribe audio from a given video file (simulating an Instagram Reel).

**Context for Cursor:**
*   **Project:** AI Travel Planner
*   **Module:** Video Processing Module (Instagram Reels)
*   **Component:** Speech-to-Text (STT) Integration
*   **Technology Stack:** Python. We will use Google Cloud Speech-to-Text API for this. (If another STT service like AWS Transcribe is preferred, please specify).
*   **Assumptions:** The video file will be provided locally for this step. We are not handling video download from Instagram yet.
*   **Relevant PRD Requirement:** FR1.3: The system shall utilize Speech-to-Text (STT) to transcribe audio from the Reel.
*   **Relevant To-Do Item:** 2.1 Core AI/NLP Development - Video Processing Module (Instagram Reels) - Implement Speech-to-Text (STT) service.

**Cursor Prompt:**

```
As an expert Python developer specializing in AI and cloud integrations, implement a Python script that uses the Google Cloud Speech-to-Text API to transcribe audio from a video file.

1.  **Setup:** Provide instructions on how to set up Google Cloud credentials (e.g., setting `GOOGLE_APPLICATION_CREDENTIALS` environment variable).
2.  **Function:** Create a Python function `transcribe_video_audio(video_path)` that takes the local path to a video file as input.
3.  **Audio Extraction (Conceptual):** Explain that for a real scenario, audio would need to be extracted from the video first (e.g., using `ffmpeg`). For this prompt, assume a pre-extracted audio file (e.g., `audio.flac` or `audio.wav`) is available or provide a placeholder for where `ffmpeg` command would be used.
4.  **Transcription:** Use the Google Cloud Speech-to-Text client to perform long-running audio transcription. Assume the audio is in English.
5.  **Output:** The function should return the full transcribed text. Include example usage with a dummy video path.

Provide the complete Python code and clear setup instructions.
```

---

### **Prompting for Computer Vision Integration**

**Objective:** Integrate a Computer Vision service to identify landmarks, locations, and activities from video frames (simulating an Instagram Reel).

**Context for Cursor:**
*   **Project:** AI Travel Planner
*   **Module:** Video Processing Module (Instagram Reels)
*   **Component:** Computer Vision Integration
*   **Technology Stack:** Python. We will use Google Cloud Vision AI for this. (If another CV service like AWS Rekognition is preferred, please specify).
*   **Assumptions:** We will process individual image frames extracted from the video. We are not handling video frame extraction yet; assume image files are provided locally.
*   **Relevant PRD Requirement:** FR1.4: The system shall use Computer Vision to identify landmarks, locations, and activities from video frames.
*   **Relevant To-Do Item:** 2.1 Core AI/NLP Development - Video Processing Module (Instagram Reels) - Integrate Computer Vision service.

**Cursor Prompt:**

```
As an expert Python developer specializing in AI and cloud integrations, implement a Python script that uses the Google Cloud Vision AI API to analyze images (video frames) for landmarks, labels (general objects/activities), and web entities (related web pages/entities).

1.  **Setup:** Provide instructions on how to set up Google Cloud credentials (e.g., setting `GOOGLE_APPLICATION_CREDENTIALS` environment variable).
2.  **Function:** Create a Python function `analyze_image_for_travel_insights(image_path)` that takes the local path to an image file as input.
3.  **Analysis:** Use the Google Cloud Vision AI client to perform:
    *   **Landmark Detection:** Identify famous landmarks.
    *   **Label Detection:** Identify general objects, scenes, and activities (e.g., "beach," "hiking," "restaurant").
    *   **Web Detection:** Find visually similar images and related web entities, which can help identify specific locations or businesses.
4.  **Output:** The function should return a structured dictionary containing detected landmarks, labels, and relevant web entities. Include example usage with a dummy image path.

Provide the complete Python code and clear setup instructions.
```

---

### **Prompting for Named Entity Recognition (NER)**

**Objective:** Extract specific named entities (locations, activities, points of interest) from text, combining insights from STT and potentially other sources.

**Context for Cursor:**
*   **Project:** AI Travel Planner
*   **Module:** Video Processing Module (Instagram Reels)
*   **Component:** Named Entity Recognition (NER)
*   **Technology Stack:** Python. We will use a popular NLP library like spaCy or a pre-trained model from Hugging Face Transformers for this. (If a specific NER tool or service is preferred, please specify).
*   **Assumptions:** This prompt focuses on processing text data, which would come from the STT output.
*   **Relevant PRD Requirement:** FR1.5: The system shall extract named entities (e.g., city names, attraction names) from transcribed text and visual cues.
*   **Relevant To-Do Item:** 2.1 Core AI/NLP Development - Video Processing Module (Instagram Reels) - Develop Named Entity Recognition (NER) models.

**Cursor Prompt:**

```
As an expert Python developer with strong NLP skills, implement a Python script that performs Named Entity Recognition (NER) on given text to extract travel-related entities such as locations (cities, countries, landmarks), organizations (e.g., airlines, hotels), and potentially activities.

1.  **Library:** Use the spaCy library for NER. Provide instructions on how to install spaCy and download a suitable English model (e.g., `en_core_web_sm`).
2.  **Function:** Create a Python function `extract_travel_entities(text)` that takes a string of text as input.
3.  **Entity Extraction:** The function should process the text and identify entities. Focus on entity types relevant to travel, such as GPE (Geopolitical Entity - cities, countries, states), LOC (Location - non-GPE locations like mountains, rivers), ORG (Organization - potentially airlines, hotel chains), and potentially custom patterns for activities if spaCy's default entities are insufficient.
4.  **Output:** The function should return a dictionary or list of dictionaries, where each entry contains the extracted entity text, its label (e.g., 'GPE', 'LOC'), and its type (e.g., 'city', 'country', 'landmark'). Include example usage with a sample travel-related sentence.

Provide the complete Python code and clear setup instructions.
```

---

### **Prompting for Sentiment Analysis**

**Objective:** Perform sentiment analysis on the extracted text to understand the travel mood or tone of the Instagram Reel.

**Context for Cursor:**
*   **Project:** AI Travel Planner
*   **Module:** Video Processing Module (Instagram Reels)
*   **Component:** Sentiment Analysis
*   **Technology Stack:** Python. We will use a pre-trained sentiment analysis model from the Hugging Face Transformers library (e.g., `distilbert-base-uncased-finetuned-sst-2-english`).
*   **Assumptions:** This prompt focuses on processing text data, which would come from the STT output or other textual cues.
*   **Relevant PRD Requirement:** FR1.6: The system shall perform sentiment analysis on the Reel content to understand the travel mood/tone.
*   **Relevant To-Do Item:** 2.1 Core AI/NLP Development - Video Processing Module (Instagram Reels) - Implement sentiment analysis.

**Cursor Prompt:**

```
As an expert Python developer with strong NLP skills, implement a Python script that performs sentiment analysis on given text to determine its emotional tone (e.g., positive, negative, neutral).

1.  **Library:** Use the Hugging Face Transformers library. Provide instructions on how to install the library and download a suitable pre-trained sentiment analysis model (e.g., `distilbert-base-uncased-finetuned-sst-2-english`).
2.  **Function:** Create a Python function `analyze_sentiment(text)` that takes a string of text as input.
3.  **Sentiment Prediction:** The function should use the loaded model to predict the sentiment of the input text.
4.  **Output:** The function should return the predicted sentiment label (e.g., 'POSITIVE', 'NEGATIVE', 'NEUTRAL') and its associated score. Include example usage with a sample travel-related sentence.

Provide the complete Python code and clear setup instructions.
```

---

This completes the initial set of prompts for the **Video Processing Module (Instagram Reels)**. Each prompt is designed to be self-contained for Cursor to generate specific code components. Once these individual components are built, the next step would be to integrate them into a cohesive workflow.




## 2.1 Core AI/NLP Development (Continued)

#### 2.1.2 Reddit Insight Extraction Module

This module is crucial for enriching itineraries with authentic, community-vetted recommendations. It involves integrating with the Reddit API and applying advanced NLP techniques to extract valuable insights.

**Goal:** Implement functionalities for connecting to the Reddit API, continuously monitoring subreddits, and extracting travel recommendations and insights using NLP.

---

### **Prompting for Reddit API Integration and Data Ingestion**

**Objective:** Set up a Python script to connect to the Reddit API and fetch posts/comments from specified travel subreddits.

**Context for Cursor:**
*   **Project:** AI Travel Planner
*   **Module:** Reddit Insight Extraction Module
*   **Component:** Reddit API Integration
*   **Technology Stack:** Python. We will use the `PRAW` (Python Reddit API Wrapper) library.
*   **Assumptions:** User has created a Reddit API application and has `client_id`, `client_secret`, `user_agent`, and optionally `username`/`password` for script-based authentication.
*   **Relevant PRD Requirement:** FR2.1: The system shall connect to the Reddit API to access posts and comments from designated travel subreddits.
*   **Relevant To-Do Item:** 2.1 Core AI/NLP Development - Reddit Insight Extraction Module - Set up Reddit API integration.

**Cursor Prompt:**

```
As an expert Python developer, create a script that uses the PRAW library to connect to the Reddit API and fetch recent posts from a list of specified subreddits.

1.  **Setup:** Provide instructions on how to install PRAW and how to configure Reddit API credentials (client ID, client secret, user agent) securely, preferably using environment variables.
2.  **Function:** Create a Python function `fetch_reddit_posts(subreddit_names, limit=10)` that takes a list of subreddit names (e.g., `['travel', 'solotravel']`) and an optional limit for the number of posts per subreddit.
3.  **Fetching Posts:** For each subreddit, fetch the top `limit` posts. For each post, extract its title, selftext (body), and URL.
4.  **Output:** The function should return a list of dictionaries, where each dictionary represents a post with its extracted details. Include example usage.

Provide the complete Python code and clear setup instructions.
```

---

### **Prompting for Advanced NLP for Reddit Insights (Topic Modeling & NER)**

**Objective:** Apply advanced NLP techniques to extract themes and entities from Reddit post and comment text.

**Context for Cursor:**
*   **Project:** AI Travel Planner
*   **Module:** Reddit Insight Extraction Module
*   **Component:** Advanced NLP
*   **Technology Stack:** Python. We will use `gensim` for topic modeling (LDA) and `spaCy` for NER (building on the previous NER prompt).
*   **Assumptions:** We have a collection of text data from Reddit posts/comments.
*   **Relevant PRD Requirement:** FR2.3: The system shall apply Natural Language Processing (NLP) techniques (e.g., topic modeling, NER, sentiment analysis) to extract travel recommendations and insights from Reddit content.
*   **Relevant To-Do Item:** 2.1 Core AI/NLP Development - Reddit Insight Extraction Module - Develop NLP models for topic modeling, advanced NER.

**Cursor Prompt:**

```
As an expert Python developer with strong NLP skills, create a script that performs topic modeling and Named Entity Recognition (NER) on a collection of text documents (e.g., Reddit posts).

1.  **Setup:** Provide instructions to install `gensim` and `spaCy`, and download the `en_core_web_sm` spaCy model.
2.  **Topic Modeling Function:** Create a function `perform_topic_modeling(documents, num_topics=5)` that takes a list of text strings (documents) as input. This function should:
    *   Preprocess the text (tokenization, remove stopwords, lemmatization).
    *   Create a dictionary and a corpus from the preprocessed documents.
    *   Train an LDA (Latent Dirichlet Allocation) model.
    *   Return the trained LDA model and its topics with associated keywords.
3.  **Enhanced NER Function:** Re-use or adapt the previous `extract_travel_entities` function to also identify common travel-related entities (locations, organizations, events) from the text. Ensure it can handle a list of documents.
4.  **Integration:** Show how to use both functions on a sample list of Reddit-like text snippets.
5.  **Output:** Display the identified topics and extracted entities for the sample data.

Provide the complete Python code and clear setup instructions.
```

---

#### 2.1.3 Itinerary Generation Engine

This is the core intelligence that synthesizes all gathered information into coherent travel itineraries. It relies heavily on a Large Language Model (LLM) and sophisticated prompt engineering.

**Goal:** Implement the LLM integration, prompt engineering, and basic itinerary generation logic.

---

### **Prompting for LLM Integration and Basic Itinerary Generation**

**Objective:** Integrate with an LLM and craft a basic prompt to generate a travel itinerary based on extracted information and user preferences.

**Context for Cursor:**
*   **Project:** AI Travel Planner
*   **Module:** Itinerary Generation Engine
*   **Component:** LLM Integration
*   **Technology Stack:** Python. We will use the OpenAI API (or Google Gemini API if preferred).
*   **Assumptions:** We have extracted locations, activities, and sentiment from Instagram Reels and Reddit. User preferences (e.g., duration, budget) are available.
*   **Relevant PRD Requirement:** FR3.1: The system shall generate personalized, day-by-day travel itineraries based on user prompts, Instagram Reel insights, and Reddit recommendations.
*   **Relevant To-Do Item:** 2.2 Itinerary Generation Engine - LLM Integration, Prompt Engineering, Basic Itinerary Output.

**Cursor Prompt:**

```
As an expert Python developer specializing in AI and prompt engineering, create a script that uses the OpenAI API (or Google Gemini API) to generate a basic travel itinerary.

1.  **Setup:** Provide instructions on how to set up the OpenAI API key (or Google Gemini API key) as an environment variable.
2.  **Function:** Create a Python function `generate_itinerary(destination, duration_days, interests, extracted_insights)` that takes:
    *   `destination` (string): e.g., "Paris"
    *   `duration_days` (int): e.g., 3
    *   `interests` (list of strings): e.g., `['history', 'food', 'art']`
    *   `extracted_insights` (string): A summary of key locations, activities, and recommendations extracted from Instagram Reels and Reddit (e.g., "Hidden gem cafe in Le Marais, highly recommended by Reddit users for its pastries.").
3.  **Prompt Construction:** Construct a clear and concise prompt for the LLM that instructs it to generate a day-by-day travel itinerary. The prompt should incorporate the destination, duration, interests, and extracted insights.
4.  **LLM Call:** Make an API call to the chosen LLM (e.g., `openai.chat.completions.create` or `gemini.generate_content`).
5.  **Output:** The function should return the generated itinerary text. Include example usage.

Provide the complete Python code and clear setup instructions.
```

---

#### 2.1.4 Travel Service Integration (Initial Affiliate Partners)

This phase focuses on integrating with initial affiliate partners to enable direct bookings and monetization.

**Goal:** Integrate with at least one flight and one hotel affiliate API, and implement dynamic affiliate link generation.

---

### **Prompting for Flight Affiliate API Integration (Skyscanner Example)**

**Objective:** Integrate with a flight affiliate API to search for flight options and generate affiliate links.

**Context for Cursor:**
*   **Project:** AI Travel Planner
*   **Module:** Travel Service Integration
*   **Component:** Flight Affiliate Integration
*   **Technology Stack:** Python. We will use the Skyscanner API (or a similar flight affiliate API like Kayak).
*   **Assumptions:** User has obtained necessary API keys for the chosen flight affiliate program.
*   **Relevant PRD Requirement:** FR4.1: The system shall integrate with various flight booking APIs (e.g., Skyscanner, Kayak) to provide flight options and pricing. FR4.4: The system shall dynamically generate unique affiliate links.
*   **Relevant To-Do Item:** 2.3 Travel Service Integration - API Integration (Flight), Affiliate Link Generation.

**Cursor Prompt:**

```
As an expert Python developer, create a script that integrates with the Skyscanner API (or a similar flight affiliate API if Skyscanner is not directly accessible for search, e.g., using a travel API aggregator that includes flight data) to search for flight options and construct a deep link for affiliate purposes.

1.  **Setup:** Provide instructions on how to obtain and securely use the Skyscanner API key (or chosen alternative).
2.  **Function:** Create a Python function `search_flights_and_get_affiliate_link(origin, destination, departure_date, return_date, adults=1)` that takes flight parameters as input.
3.  **API Call:** Make an API call to search for flights based on the provided parameters.
4.  **Affiliate Link Generation:** Construct a Skyscanner deep link (or equivalent for the chosen API) that, when clicked, directs the user to the flight search results on the affiliate partner's website, including your affiliate ID.
5.  **Output:** The function should return a list of flight options (e.g., flight details, price) and the generated affiliate deep link. Include example usage.

Provide the complete Python code and clear setup instructions.
```

---

### **Prompting for Hotel Affiliate API Integration (Booking.com Example)**

**Objective:** Integrate with a hotel affiliate API to search for hotel options and generate affiliate links.

**Context for Cursor:**
*   **Project:** AI Travel Planner
*   **Module:** Travel Service Integration
*   **Component:** Hotel Affiliate Integration
*   **Technology Stack:** Python. We will use the Booking.com Affiliate Partner Program API (or a similar hotel affiliate API like Expedia).
*   **Assumptions:** User has obtained necessary API keys and affiliate IDs for Booking.com.
*   **Relevant PRD Requirement:** FR4.2: The system shall integrate with various hotel booking APIs (e.g., Booking.com, Expedia) to provide accommodation options and pricing. FR4.4: The system shall dynamically generate unique affiliate links.
*   **Relevant To-Do Item:** 2.3 Travel Service Integration - API Integration (Hotel), Affiliate Link Generation.

**Cursor Prompt:**

```
As an expert Python developer, create a script that integrates with the Booking.com Affiliate Partner Program API (or a similar hotel affiliate API) to search for hotel options and construct an affiliate deep link.

1.  **Setup:** Provide instructions on how to obtain and securely use the Booking.com API key and affiliate ID.
2.  **Function:** Create a Python function `search_hotels_and_get_affiliate_link(destination, checkin_date, checkout_date, adults=1, rooms=1)` that takes hotel search parameters as input.
3.  **API Call:** Make an API call to search for hotels based on the provided parameters.
4.  **Affiliate Link Generation:** Construct a Booking.com deep link (or equivalent for the chosen API) that, when clicked, directs the user to the hotel search results or a specific hotel page on Booking.com, including your affiliate ID.
5.  **Output:** The function should return a list of hotel options (e.g., hotel name, price, rating) and the generated affiliate deep link. Include example usage.

Provide the complete Python code and clear setup instructions.
```

---

#### 2.1.5 Database Setup

Proper database design is essential for storing user data, generated itineraries, and extracted insights.

**Goal:** Set up initial database schema for core data types.

---

### **Prompting for PostgreSQL Database Setup and Schema**

**Objective:** Set up a PostgreSQL database and define initial tables for user profiles, itineraries, and extracted insights.

**Context for Cursor:**
*   **Project:** AI Travel Planner
*   **Module:** Database Layer
*   **Component:** Database Setup
*   **Technology Stack:** PostgreSQL, Python with `psycopg2` or SQLAlchemy.
*   **Assumptions:** PostgreSQL server is accessible (local or remote).
*   **Relevant PRD Requirement:** Database Layer - Relational Database (e.g., PostgreSQL) for structured data.
*   **Relevant To-Do Item:** 2.4 Database Setup - Choose and set up initial database, Design database schema.

**Cursor Prompt:**

```
As an expert Python developer and database administrator, create a Python script that connects to a PostgreSQL database and sets up the initial schema for an AI travel planner application.

1.  **Setup:** Provide instructions on how to install PostgreSQL and `psycopg2` (or SQLAlchemy). Explain how to configure database connection details (host, port, user, password, dbname) securely.
2.  **Database Connection:** Implement a function to establish a connection to the PostgreSQL database.
3.  **Schema Definition:** Define SQL `CREATE TABLE` statements for the following tables:
    *   `users`: `user_id` (PK), `username`, `email`, `password_hash`, `created_at`, `last_login`.
    *   `itineraries`: `itinerary_id` (PK), `user_id` (FK to users), `title`, `destination`, `duration_days`, `generated_text`, `created_at`, `last_updated`.
    *   `extracted_insights`: `insight_id` (PK), `source` (e.g., 'instagram_reel', 'reddit_post'), `source_url`, `extracted_text`, `entities` (JSONB for NER output), `sentiment` (JSONB), `created_at`.
    *   `affiliate_clicks`: `click_id` (PK), `user_id` (FK), `itinerary_id` (FK), `affiliate_partner`, `service_type` (e.g., 'flight', 'hotel'), `affiliate_link`, `clicked_at`.
4.  **Execution:** The script should connect to the database and execute these `CREATE TABLE` statements. Include error handling.
5.  **Output:** Confirm successful table creation. Include example usage.

Provide the complete Python code and clear setup instructions.
```

---

#### 2.1.6 Frontend Development (MVP - Continued)

Building on the initial URL input, this section focuses on displaying the generated itinerary and integrating affiliate links within the UI.

**Goal:** Develop the frontend components to display itineraries and make affiliate links clickable.

---

### **Prompting for Itinerary Display and Affiliate Link Integration in Frontend**

**Objective:** Enhance the Flask web application to display a generated itinerary and embed clickable affiliate links.

**Context for Cursor:**
*   **Project:** AI Travel Planner
*   **Module:** Frontend Application
*   **Component:** Itinerary Display
*   **Technology Stack:** Python with Flask for backend, HTML/CSS/JavaScript for frontend.
*   **Assumptions:** The Flask app can receive itinerary data (text) and a list of affiliate links from the backend.
*   **Relevant PRD Requirement:** FR5.3: The system shall display itineraries in a clear, organized, and interactive format. FR5.4: The system shall seamlessly embed affiliate links within the itinerary with clear calls-to-action.
*   **Relevant To-Do Item:** 2.5 Frontend Development (MVP) - Display the generated itinerary, Integrate clickable affiliate links.

**Cursor Prompt:**

```
As an expert Python/Flask and frontend developer, enhance the existing Flask web application (`app.py` and `index.html`) to display a generated travel itinerary and integrate clickable affiliate links.

1.  **Flask Backend (`app.py`):**
    *   Modify the Flask route to accept a POST request that includes both the Instagram Reel URL (as before) AND a simulated generated itinerary text, along with a list of simulated affiliate links (e.g., `[{'text': 'Book Flights', 'url': 'http://example.com/flight-affiliate-link'}, {'text': 'Find Hotels', 'url': 'http://example.com/hotel-affiliate-link'}]`).
    *   Pass this data to the HTML template.
2.  **HTML Frontend (`index.html`):**
    *   Add a new section to display the generated itinerary text. Use appropriate HTML tags (e.g., `<pre>` or `<p>`) to maintain formatting.
    *   Below the itinerary, create a section to display the affiliate links. Each link should be a clickable button or a clear hyperlink.
    *   Ensure the layout is responsive and user-friendly.
3.  **Styling:** Add basic CSS to make the itinerary section and affiliate links visually appealing and distinct.
4.  **Example Usage:** Show how the Flask app would render with sample itinerary text and affiliate links.

Provide all necessary updated code (app.py, index.html) and instructions on how to run the Flask application.
```

---

This guide provides a comprehensive set of prompts for Cursor to tackle the initial development phases of your AI Travel Planner. Remember to provide Cursor with the necessary context, including relevant file contents and specific requirements, for each prompt. As you progress, you can combine these components and refine the prompts to build a cohesive and functional application. Good luck!

