"""
Google Gemini Pro Integration for Itinerary Generation
Uses Gemini Pro API to generate personalized travel itineraries
"""
import logging
from typing import Dict, Optional
import json

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False
    logging.warning("Google Generative AI not available. Install: pip install google-generativeai")

logger = logging.getLogger(__name__)


class GeminiItineraryGenerator:
    """Generate travel itineraries using Google Gemini Pro"""
    
    def __init__(self, api_key: str):
        """Initialize Gemini Pro client"""
        self.api_key = api_key
        self.model = None
        
        if GEMINI_AVAILABLE and api_key:
            try:
                genai.configure(api_key=api_key)
                self.model = genai.GenerativeModel('gemini-pro')
                logger.info("Gemini Pro initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize Gemini Pro: {e}")
    
    def generate_itinerary(self, extracted_insights: Dict, user_preferences: Dict) -> Dict:
        """
        Generate personalized itinerary from extracted insights
        
        Args:
            extracted_insights: Insights from video processing
            user_preferences: User preferences (duration, budget, style)
        
        Returns:
            Generated itinerary dictionary
        """
        if not self.model:
            logger.warning("Gemini Pro not available. Using mock itinerary.")
            return self._mock_itinerary(extracted_insights, user_preferences)
        
        try:
            # Build comprehensive prompt
            prompt = self._build_prompt(extracted_insights, user_preferences)
            
            logger.info("Generating itinerary with Gemini Pro...")
            response = self.model.generate_content(prompt)
            
            # Parse response
            itinerary_text = response.text
            
            # Try to extract JSON if present, otherwise return structured text
            itinerary_data = self._parse_itinerary_response(itinerary_text)
            
            return {
                'success': True,
                'itinerary': itinerary_data,
                'raw_response': itinerary_text
            }
        
        except Exception as e:
            logger.error(f"Itinerary generation failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'itinerary': self._mock_itinerary(extracted_insights, user_preferences)
            }
    
    def _build_prompt(self, insights: Dict, preferences: Dict) -> str:
        """Build comprehensive prompt for Gemini Pro"""
        
        # Extract key information
        locations = insights.get('entities', {}).get('locations', [])
        activities = insights.get('entities', {}).get('activities', [])
        mood = insights.get('sentiment', {}).get('travel_mood', {})
        
        primary_mood = mood.get('primary_mood', 'balanced')
        activity_level = mood.get('activity_preference', 'moderate')
        travel_style = mood.get('travel_style', 'solo')
        
        duration = preferences.get('duration_days', 5)
        budget = preferences.get('budget', 'medium')
        travelers = preferences.get('travelers', 1)
        interests = preferences.get('interests', [])
        
        prompt = f"""You are an expert travel planner specializing in creating personalized, detailed itineraries.

Based on an Instagram Reel analysis, create a comprehensive {duration}-day travel itinerary with the following information:

**EXTRACTED FROM VIDEO:**
- Destinations Detected: {', '.join(locations[:5]) if locations else 'Not specified'}
- Activities Shown: {', '.join(activities[:10]) if activities else 'Various activities'}
- Travel Mood: {primary_mood}
- Activity Level: {activity_level}
- Travel Style: {travel_style}

**USER PREFERENCES:**
- Duration: {duration} days
- Budget Level: {budget}
- Number of Travelers: {travelers}
- Additional Interests: {', '.join(interests) if interests else 'Open to suggestions'}

**REQUIREMENTS:**
1. Create a day-by-day itinerary (Day 1, Day 2, etc.)
2. For each day, include:
   - Morning activities (with approximate times)
   - Afternoon activities
   - Evening activities
   - Dining recommendations (breakfast, lunch, dinner spots)
   - Estimated daily cost
   - Transportation tips between locations
   - Insider tips and local recommendations

3. Match the {primary_mood} mood and {activity_level} activity level
4. Keep budget in mind ({budget} level)
5. Optimize for {travelers} traveler(s)
6. Include practical information:
   - Best times to visit attractions
   - Booking requirements
   - What to bring/wear
   - Local customs to be aware of

7. Format the response in clear sections:
   - **Overview** (trip summary, best time to go, what to pack)
   - **Daily Itinerary** (day-by-day breakdown)
   - **Budget Breakdown** (estimated costs)
   - **Practical Tips** (transportation, safety, local customs)
   - **Booking Recommendations** (where to book hotels, flights, activities)

Make the itinerary exciting, practical, and personalized to the traveler's preferences!"""

        return prompt
    
    def _parse_itinerary_response(self, response_text: str) -> Dict:
        """Parse Gemini Pro response into structured format"""
        
        # Try to extract structured sections
        sections = {
            'overview': '',
            'daily_itinerary': [],
            'budget': '',
            'tips': '',
            'bookings': ''
        }
        
        # Simple parsing - look for day markers
        lines = response_text.split('\n')
        current_section = 'overview'
        current_day = None
        day_content = []
        
        for line in lines:
            line_stripped = line.strip()
            
            # Check for section headers
            if '**Overview**' in line or '**OVERVIEW**' in line:
                current_section = 'overview'
                continue
            elif '**Daily Itinerary**' in line or '**DAILY ITINERARY**' in line:
                current_section = 'daily'
                continue
            elif '**Budget**' in line:
                current_section = 'budget'
                continue
            elif '**Tips**' in line or '**Practical Tips**' in line:
                current_section = 'tips'
                continue
            elif '**Booking**' in line:
                current_section = 'bookings'
                continue
            
            # Check for day markers (Day 1, Day 2, etc.)
            if line_stripped.startswith('**Day ') or line_stripped.startswith('Day '):
                if current_day and day_content:
                    sections['daily_itinerary'].append({
                        'day': current_day,
                        'content': '\n'.join(day_content)
                    })
                current_day = line_stripped
                day_content = []
                continue
            
            # Add content to appropriate section
            if current_section == 'daily' and current_day:
                day_content.append(line)
            elif current_section == 'overview':
                sections['overview'] += line + '\n'
            elif current_section == 'budget':
                sections['budget'] += line + '\n'
            elif current_section == 'tips':
                sections['tips'] += line + '\n'
            elif current_section == 'bookings':
                sections['bookings'] += line + '\n'
        
        # Add last day if exists
        if current_day and day_content:
            sections['daily_itinerary'].append({
                'day': current_day,
                'content': '\n'.join(day_content)
            })
        
        # If no structured sections found, return full text
        if not sections['daily_itinerary']:
            sections['full_text'] = response_text
        
        return sections
    
    def _mock_itinerary(self, insights: Dict, preferences: Dict) -> Dict:
        """Generate mock itinerary for testing"""
        duration = preferences.get('duration_days', 5)
        
        daily_itinerary = []
        for day in range(1, duration + 1):
            daily_itinerary.append({
                'day': f'Day {day}',
                'content': f'''**Morning:**
- Visit local attractions
- Breakfast at recommended café

**Afternoon:**
- Main activity of the day
- Lunch at local restaurant

**Evening:**
- Dinner and evening exploration
- Rest and prepare for next day

**Estimated Cost:** $100-150'''
            })
        
        return {
            'overview': 'This is a mock itinerary. Configure Google Gemini Pro API key for real itinerary generation.',
            'daily_itinerary': daily_itinerary,
            'budget': 'Total estimated cost: $500-750',
            'tips': 'Configure API key for personalized tips',
            'bookings': 'Booking recommendations will appear here',
            'mock': True
        }
    
    def refine_itinerary(self, current_itinerary: Dict, user_feedback: str) -> Dict:
        """
        Refine existing itinerary based on user feedback
        
        Args:
            current_itinerary: Current itinerary to refine
            user_feedback: User's refinement requests
        
        Returns:
            Refined itinerary
        """
        if not self.model:
            return {'success': False, 'error': 'Gemini Pro not available'}
        
        try:
            prompt = f"""You are a travel planner. Refine the following itinerary based on user feedback.

**CURRENT ITINERARY:**
{json.dumps(current_itinerary, indent=2)}

**USER FEEDBACK:**
{user_feedback}

Please provide an updated itinerary that addresses the user's feedback while maintaining the overall structure and practicality."""

            response = self.model.generate_content(prompt)
            itinerary_data = self._parse_itinerary_response(response.text)
            
            return {
                'success': True,
                'itinerary': itinerary_data,
                'raw_response': response.text
            }
        
        except Exception as e:
            logger.error(f"Itinerary refinement failed: {str(e)}")
            return {'success': False, 'error': str(e)}


# Example usage
if __name__ == "__main__":
    import os
    from dotenv import load_dotenv
    
    load_dotenv()
    logging.basicConfig(level=logging.INFO)
    
    api_key = os.getenv('GOOGLE_AI_API_KEY', '')
    generator = GeminiItineraryGenerator(api_key)
    
    # Example insights
    insights = {
        'entities': {
            'locations': ['Paris', 'Eiffel Tower', 'Louvre'],
            'activities': ['sightseeing', 'museum', 'dining']
        },
        'sentiment': {
            'travel_mood': {
                'primary_mood': 'cultural',
                'activity_preference': 'moderate',
                'travel_style': 'couple'
            }
        }
    }
    
    preferences = {
        'duration_days': 3,
        'budget': 'medium',
        'travelers': 2
    }
    
    result = generator.generate_itinerary(insights, preferences)
    print("Generated Itinerary:")
    print(json.dumps(result['itinerary'], indent=2))
