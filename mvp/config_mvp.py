"""
Configuration for MVP
Centralized configuration management
"""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


class ConfigMVP:
    """Configuration class for MVP"""
    
    def __init__(self):
        # Google AI Configuration
        self.google_credentials_path = os.getenv('GOOGLE_APPLICATION_CREDENTIALS', '')
        self.google_ai_api_key = os.getenv('GOOGLE_AI_API_KEY', '')
        
        # Reddit Configuration
        self.reddit_client_id = os.getenv('REDDIT_CLIENT_ID', '')
        self.reddit_client_secret = os.getenv('REDDIT_CLIENT_SECRET', '')
        self.reddit_user_agent = os.getenv('REDDIT_USER_AGENT', 'TravelPlannerMVP/1.0')
        
        # Affiliate Configuration
        self.booking_affiliate_id = os.getenv('BOOKING_COM_AFFILIATE_ID', '')
        self.skyscanner_api_key = os.getenv('SKYSCANNER_API_KEY', '')
        self.viator_api_key = os.getenv('VIATOR_API_KEY', '')
        self.expedia_api_key = os.getenv('EXPEDIA_API_KEY', '')
        
        # Database Configuration
        self.database_path = os.getenv('DATABASE_PATH', 'data/travel_planner.db')
        
        # Processing Configuration
        self.max_video_duration = int(os.getenv('MAX_VIDEO_DURATION', 600))
        self.frame_extraction_interval = int(os.getenv('FRAME_EXTRACTION_INTERVAL', 3))
        self.max_frames_per_video = int(os.getenv('MAX_FRAMES_PER_VIDEO', 15))
        
        # Cache Configuration
        self.enable_cache = os.getenv('ENABLE_CACHE', 'true').lower() == 'true'
        self.cache_ttl = int(os.getenv('CACHE_TTL', 3600))
        
        # Feature Flags
        self.enable_video_processing = os.getenv('ENABLE_VIDEO_PROCESSING', 'true').lower() == 'true'
        self.enable_reddit_integration = os.getenv('ENABLE_REDDIT_INTEGRATION', 'true').lower() == 'true'
        self.enable_affiliate_links = os.getenv('ENABLE_AFFILIATE_LINKS', 'false').lower() == 'true'
        
        # File Paths
        self.upload_folder = 'uploads'
        self.temp_folder = 'temp'
        
        # Create necessary directories
        Path(self.upload_folder).mkdir(exist_ok=True)
        Path(self.temp_folder).mkdir(exist_ok=True)
        Path(os.path.dirname(self.database_path)).mkdir(exist_ok=True)
    
    def validate(self):
        """Validate critical configuration"""
        errors = []
        
        if not self.google_ai_api_key:
            errors.append("GOOGLE_AI_API_KEY is required for Gemini Pro")
        
        if self.enable_video_processing and not self.google_credentials_path:
            errors.append("GOOGLE_APPLICATION_CREDENTIALS required for video processing")
        
        if errors:
            raise ValueError(f"Configuration errors: {', '.join(errors)}")
        
        return True
    
    @property
    def is_reddit_configured(self):
        """Check if Reddit is properly configured"""
        return bool(self.reddit_client_id and self.reddit_client_secret)
    
    @property
    def has_affiliate_config(self):
        """Check if any affiliate integration is configured"""
        return bool(
            self.booking_affiliate_id or
            self.skyscanner_api_key or
            self.viator_api_key or
            self.expedia_api_key
        )
