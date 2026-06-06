"""
Configuration management for the Travel Planner Agent
"""
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field

# Load environment variables
load_dotenv()


class Config(BaseModel):
    """Main configuration class"""
    
    # OpenAI Settings
    openai_api_key: str = Field(default_factory=lambda: os.getenv("OPENAI_API_KEY", ""))
    openai_model: str = Field(default="gpt-4-turbo")
    
    # Reddit API Settings
    reddit_client_id: str = Field(default_factory=lambda: os.getenv("REDDIT_CLIENT_ID", ""))
    reddit_client_secret: str = Field(default_factory=lambda: os.getenv("REDDIT_CLIENT_SECRET", ""))
    reddit_user_agent: str = Field(default_factory=lambda: os.getenv("REDDIT_USER_AGENT", "TravelPlannerBot/1.0"))
    
    # Booking API Settings
    booking_com_api_key: str = Field(default_factory=lambda: os.getenv("BOOKING_COM_API_KEY", ""))
    skyscanner_api_key: str = Field(default_factory=lambda: os.getenv("SKYSCANNER_API_KEY", ""))
    amadeus_api_key: str = Field(default_factory=lambda: os.getenv("AMADEUS_API_KEY", ""))
    amadeus_api_secret: str = Field(default_factory=lambda: os.getenv("AMADEUS_API_SECRET", ""))
    
    # General Settings
    debug_mode: bool = Field(default_factory=lambda: os.getenv("DEBUG_MODE", "false").lower() == "true")
    log_level: str = Field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO"))
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global config instance
config = Config()


def validate_config():
    """Validate that required configuration is present"""
    if not config.openai_api_key:
        raise ValueError("OPENAI_API_KEY is required. Please set it in .env file")
    
    print("✓ Configuration loaded successfully")
    if config.debug_mode:
        print("  - Debug mode: ENABLED")
        print(f"  - Model: {config.openai_model}")
        print(f"  - Reddit API: {'Configured' if config.reddit_client_id else 'Not configured'}")
