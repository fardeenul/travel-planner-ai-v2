"""
Instagram/Reels content extraction tool
Extracts travel-related information from Instagram posts and Reels
"""
import re
import requests
from typing import Dict, List, Optional
import instaloader


class InstagramExtractor:
    """Extract travel information from Instagram posts and Reels"""
    
    def __init__(self):
        self.loader = instaloader.Instaloader()
        self.destination_patterns = [
            r'#(\w+)',  # Hashtags
            r'@(\w+)',  # Locations
        ]
    
    def extract_from_url(self, url: str) -> Dict:
        """
        Extract travel information from an Instagram URL
        
        Args:
            url: Instagram post or Reel URL
            
        Returns:
            Dictionary containing extracted information
        """
        try:
            # Extract shortcode from URL
            shortcode = self._extract_shortcode(url)
            if not shortcode:
                return {"error": "Invalid Instagram URL"}
            
            # Get post data
            post = instaloader.Post.from_shortcode(self.loader.context, shortcode)
            
            # Extract relevant information
            extracted_data = {
                "caption": post.caption or "",
                "hashtags": self._extract_hashtags(post.caption or ""),
                "location": post.location.name if post.location else None,
                "date": post.date_utc.isoformat(),
                "likes": post.likes,
                "url": url,
                "type": "reel" if post.is_video else "post",
            }
            
            # Extract destinations and activities from caption
            extracted_data["destinations"] = self._extract_destinations(post.caption or "")
            extracted_data["activities"] = self._extract_activities(post.caption or "")
            
            return extracted_data
            
        except Exception as e:
            return {"error": f"Failed to extract from Instagram: {str(e)}"}
    
    def extract_from_username(self, username: str, max_posts: int = 10) -> List[Dict]:
        """
        Extract travel content from a user's profile
        
        Args:
            username: Instagram username
            max_posts: Maximum number of posts to analyze
            
        Returns:
            List of extracted data from recent posts
        """
        try:
            profile = instaloader.Profile.from_username(self.loader.context, username)
            posts_data = []
            
            for post in profile.get_posts():
                if len(posts_data) >= max_posts:
                    break
                
                # Filter for travel-related content
                if self._is_travel_related(post.caption or ""):
                    extracted_data = {
                        "caption": post.caption or "",
                        "hashtags": self._extract_hashtags(post.caption or ""),
                        "location": post.location.name if post.location else None,
                        "date": post.date_utc.isoformat(),
                        "url": f"https://www.instagram.com/p/{post.shortcode}/",
                        "type": "reel" if post.is_video else "post",
                    }
                    posts_data.append(extracted_data)
            
            return posts_data
            
        except Exception as e:
            return [{"error": f"Failed to extract from profile: {str(e)}"}]
    
    def _extract_shortcode(self, url: str) -> Optional[str]:
        """Extract shortcode from Instagram URL"""
        patterns = [
            r'instagram.com/p/([A-Za-z0-9_-]+)',
            r'instagram.com/reel/([A-Za-z0-9_-]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        return None
    
    def _extract_hashtags(self, text: str) -> List[str]:
        """Extract hashtags from text"""
        return re.findall(r'#(\w+)', text)
    
    def _extract_destinations(self, text: str) -> List[str]:
        """Extract potential destination names from text"""
        # Common travel-related keywords
        travel_keywords = [
            'visit', 'travel', 'trip', 'destination', 'explore',
            'adventure', 'vacation', 'holiday', 'tour'
        ]
        
        destinations = []
        words = text.split()
        
        for i, word in enumerate(words):
            if word.lower() in travel_keywords and i + 1 < len(words):
                # Get the next word as potential destination
                potential_dest = words[i + 1].strip('.,!?')
                if potential_dest and len(potential_dest) > 2:
                    destinations.append(potential_dest)
        
        return destinations
    
    def _extract_activities(self, text: str) -> List[str]:
        """Extract activities mentioned in text"""
        activity_keywords = [
            'hiking', 'swimming', 'diving', 'snorkeling', 'surfing',
            'skiing', 'sightseeing', 'shopping', 'restaurant', 'museum',
            'beach', 'mountain', 'temple', 'park', 'food', 'cuisine'
        ]
        
        text_lower = text.lower()
        found_activities = [
            activity for activity in activity_keywords
            if activity in text_lower
        ]
        
        return found_activities
    
    def _is_travel_related(self, text: str) -> bool:
        """Check if content is travel-related"""
        travel_indicators = [
            'travel', 'trip', 'vacation', 'holiday', 'tour', 'visit',
            'explore', 'adventure', 'destination', 'journey', 'wanderlust'
        ]
        
        text_lower = text.lower()
        return any(indicator in text_lower for indicator in travel_indicators)


# Tool description for OpenAI function calling
instagram_tool_schema = {
    "type": "function",
    "function": {
        "name": "extract_instagram_content",
        "description": "Extract travel information from Instagram posts or Reels. Can analyze a specific post URL or scan a user's profile for travel content.",
        "parameters": {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "Instagram post or Reel URL to extract from"
                },
                "username": {
                    "type": "string",
                    "description": "Instagram username to scan for travel posts"
                },
                "max_posts": {
                    "type": "integer",
                    "description": "Maximum number of posts to analyze from profile (default: 10)"
                }
            },
            "oneOf": [
                {"required": ["url"]},
                {"required": ["username"]}
            ]
        }
    }
}
