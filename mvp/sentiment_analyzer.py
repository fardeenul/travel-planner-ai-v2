"""
Sentiment Analysis Module
Analyzes travel mood and style preferences from content
"""
import logging
from typing import Dict
import re

try:
    from transformers import pipeline
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False
    logging.warning("Transformers not available. Install: pip install transformers torch")

logger = logging.getLogger(__name__)


class SentimentAnalyzer:
    """Analyze sentiment and travel mood from text"""
    
    def __init__(self):
        """Initialize sentiment analyzer"""
        self.sentiment_pipeline = None
        
        if TRANSFORMERS_AVAILABLE:
            try:
                self.sentiment_pipeline = pipeline(
                    "sentiment-analysis",
                    model="distilbert-base-uncased-finetuned-sst-2-english"
                )
                logger.info("Sentiment analysis model loaded successfully")
            except Exception as e:
                logger.warning(f"Failed to load sentiment model: {e}")
        
        # Travel mood keywords
        self.mood_keywords = {
            'adventure': {
                'keywords': ['adventure', 'exciting', 'thrilling', 'adrenaline', 'extreme',
                           'climbing', 'hiking', 'trekking', 'wild', 'exploration'],
                'score': 0.0
            },
            'relaxation': {
                'keywords': ['relax', 'peaceful', 'calm', 'tranquil', 'serene', 'spa',
                           'beach', 'resort', 'unwind', 'chill', 'laid-back'],
                'score': 0.0
            },
            'cultural': {
                'keywords': ['culture', 'history', 'museum', 'heritage', 'traditional',
                           'authentic', 'local', 'art', 'architecture', 'historical'],
                'score': 0.0
            },
            'luxury': {
                'keywords': ['luxury', 'premium', 'exclusive', 'upscale', 'five-star',
                           'lavish', 'elegant', 'sophisticated', 'high-end', 'deluxe'],
                'score': 0.0
            },
            'budget': {
                'keywords': ['budget', 'affordable', 'cheap', 'backpack', 'hostel',
                           'economical', 'low-cost', 'bargain', 'value', 'frugal'],
                'score': 0.0
            },
            'romantic': {
                'keywords': ['romantic', 'couple', 'honeymoon', 'intimate', 'love',
                           'sunset', 'candlelight', 'cozy', 'together', 'date'],
                'score': 0.0
            },
            'family': {
                'keywords': ['family', 'kids', 'children', 'family-friendly', 'parent',
                           'child', 'playground', 'activities for kids'],
                'score': 0.0
            },
            'solo': {
                'keywords': ['solo', 'alone', 'independent', 'self', 'myself', 'solo travel',
                           'single traveler', 'on my own'],
                'score': 0.0
            }
        }
        
        # Activity preference indicators
        self.activity_preferences = {
            'active': ['hiking', 'biking', 'sports', 'climbing', 'running', 'adventure'],
            'moderate': ['walking', 'sightseeing', 'exploring', 'touring', 'visiting'],
            'relaxed': ['beach', 'spa', 'relaxing', 'reading', 'sunbathing', 'lounging']
        }
    
    def analyze_sentiment(self, text: str) -> Dict:
        """
        Analyze basic sentiment of text
        
        Args:
            text: Input text to analyze
        
        Returns:
            Dictionary with sentiment scores
        """
        if not self.sentiment_pipeline:
            logger.warning("Sentiment pipeline not available. Using keyword analysis.")
            return self._keyword_sentiment(text)
        
        try:
            # Split long text into chunks for model
            max_length = 512
            chunks = [text[i:i+max_length] for i in range(0, len(text), max_length)]
            
            results = []
            for chunk in chunks[:5]:  # Limit to first 5 chunks
                result = self.sentiment_pipeline(chunk)[0]
                results.append(result)
            
            # Aggregate results
            positive_count = sum(1 for r in results if r['label'] == 'POSITIVE')
            total = len(results)
            
            overall_sentiment = 'POSITIVE' if positive_count > total / 2 else 'NEGATIVE'
            confidence = sum(r['score'] for r in results) / total
            
            return {
                'overall': overall_sentiment,
                'confidence': confidence,
                'positive_ratio': positive_count / total,
                'success': True
            }
        
        except Exception as e:
            logger.error(f"Sentiment analysis failed: {str(e)}")
            return self._keyword_sentiment(text)
    
    def analyze_travel_mood(self, text: str) -> Dict:
        """
        Analyze travel mood and style from text
        
        Args:
            text: Input text to analyze
        
        Returns:
            Dictionary with mood scores and travel style
        """
        text_lower = text.lower()
        
        # Calculate mood scores based on keyword matches
        mood_scores = {}
        for mood, data in self.mood_keywords.items():
            count = sum(1 for keyword in data['keywords'] if keyword in text_lower)
            mood_scores[mood] = count / len(data['keywords'])
        
        # Determine primary mood
        primary_mood = max(mood_scores, key=mood_scores.get) if mood_scores else 'balanced'
        primary_score = mood_scores.get(primary_mood, 0.0)
        
        # Determine activity preference
        activity_scores = {}
        for level, keywords in self.activity_preferences.items():
            count = sum(1 for keyword in keywords if keyword in text_lower)
            activity_scores[level] = count
        
        activity_preference = max(activity_scores, key=activity_scores.get) if activity_scores else 'moderate'
        
        # Determine travel style (solo, couple, family, group)
        travel_style = 'solo'  # default
        if mood_scores.get('romantic', 0) > 0.1:
            travel_style = 'couple'
        elif mood_scores.get('family', 0) > 0.1:
            travel_style = 'family'
        elif 'group' in text_lower or 'friends' in text_lower:
            travel_style = 'group'
        
        # Determine budget indication
        budget_level = 'medium'  # default
        if mood_scores.get('luxury', 0) > 0.1:
            budget_level = 'high'
        elif mood_scores.get('budget', 0) > 0.1:
            budget_level = 'low'
        
        return {
            'primary_mood': primary_mood,
            'mood_confidence': primary_score,
            'all_mood_scores': mood_scores,
            'activity_preference': activity_preference,
            'travel_style': travel_style,
            'budget_indication': budget_level,
            'success': True
        }
    
    def analyze_comprehensive(self, text: str) -> Dict:
        """
        Perform comprehensive sentiment and mood analysis
        
        Args:
            text: Input text to analyze
        
        Returns:
            Combined analysis results
        """
        sentiment = self.analyze_sentiment(text)
        mood = self.analyze_travel_mood(text)
        
        return {
            'sentiment': sentiment,
            'travel_mood': mood,
            'recommendation': self._generate_recommendation(sentiment, mood)
        }
    
    def _generate_recommendation(self, sentiment: Dict, mood: Dict) -> str:
        """Generate travel recommendation based on analysis"""
        primary_mood = mood.get('primary_mood', 'balanced')
        activity = mood.get('activity_preference', 'moderate')
        style = mood.get('travel_style', 'solo')
        
        recommendations = {
            'adventure': f"An action-packed {activity} itinerary with thrilling activities",
            'relaxation': f"A peaceful, {activity}-paced getaway with spa and leisure time",
            'cultural': f"A culturally immersive journey with {activity} exploration",
            'luxury': f"An upscale, premium experience with {activity} elegance",
            'budget': f"An affordable, value-focused trip with {activity} adventures",
            'romantic': f"A romantic {activity} escape for couples",
            'family': f"A {activity}, family-friendly vacation with activities for all ages",
            'solo': f"A {activity} solo adventure with flexibility and discovery"
        }
        
        return recommendations.get(primary_mood, f"A balanced {activity} travel experience")
    
    def _keyword_sentiment(self, text: str) -> Dict:
        """Simple keyword-based sentiment analysis fallback"""
        positive_words = ['amazing', 'beautiful', 'wonderful', 'great', 'love', 'best',
                         'awesome', 'fantastic', 'excellent', 'perfect', 'stunning']
        negative_words = ['bad', 'terrible', 'worst', 'disappointing', 'awful', 'horrible',
                         'poor', 'boring', 'crowded', 'overrated', 'dirty']
        
        text_lower = text.lower()
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        if positive_count > negative_count:
            sentiment = 'POSITIVE'
        elif negative_count > positive_count:
            sentiment = 'NEGATIVE'
        else:
            sentiment = 'NEUTRAL'
        
        total = positive_count + negative_count + 1
        confidence = max(positive_count, negative_count) / total
        
        return {
            'overall': sentiment,
            'confidence': confidence,
            'positive_ratio': positive_count / total,
            'success': False,
            'method': 'keyword-based'
        }


# Example usage
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    analyzer = SentimentAnalyzer()
    
    sample_text = """
    This amazing adventure in the mountains was thrilling! We went hiking,
    rock climbing, and enjoyed the stunning views. Perfect for adrenaline junkies!
    """
    
    result = analyzer.analyze_comprehensive(sample_text)
    print("Sentiment Analysis:")
    print(f"  Overall: {result['sentiment']['overall']}")
    print(f"  Travel Mood: {result['travel_mood']['primary_mood']}")
    print(f"  Activity: {result['travel_mood']['activity_preference']}")
    print(f"  Recommendation: {result['recommendation']}")
