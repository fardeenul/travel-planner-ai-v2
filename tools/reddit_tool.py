"""
Reddit scraping tool for travel recommendations
Extracts travel tips, recommendations, and itineraries from Reddit
"""
import praw
from typing import Dict, List, Optional
from datetime import datetime
from config import config


class RedditScraper:
    """Scrape travel information from Reddit"""
    
    def __init__(self):
        """Initialize Reddit API client"""
        if config.reddit_client_id and config.reddit_client_secret:
            self.reddit = praw.Reddit(
                client_id=config.reddit_client_id,
                client_secret=config.reddit_client_secret,
                user_agent=config.reddit_user_agent
            )
        else:
            self.reddit = None
            print("⚠️  Reddit API not configured. Reddit scraping will be limited.")
    
    def search_destination(self, destination: str, limit: int = 10) -> List[Dict]:
        """
        Search Reddit for information about a destination
        
        Args:
            destination: Destination name to search for
            limit: Maximum number of posts to retrieve
            
        Returns:
            List of relevant Reddit posts
        """
        if not self.reddit:
            return [{"error": "Reddit API not configured"}]
        
        try:
            # Search in travel-related subreddits
            subreddits = ['travel', 'solotravel', 'backpacking', 'digitalnomad', 'TravelHacks']
            results = []
            
            for subreddit_name in subreddits:
                subreddit = self.reddit.subreddit(subreddit_name)
                
                for post in subreddit.search(destination, limit=limit // len(subreddits)):
                    post_data = {
                        "title": post.title,
                        "text": post.selftext,
                        "subreddit": post.subreddit.display_name,
                        "score": post.score,
                        "url": f"https://reddit.com{post.permalink}",
                        "created_at": datetime.fromtimestamp(post.created_utc).isoformat(),
                        "num_comments": post.num_comments,
                    }
                    results.append(post_data)
            
            # Sort by score
            results.sort(key=lambda x: x['score'], reverse=True)
            return results[:limit]
            
        except Exception as e:
            return [{"error": f"Failed to search Reddit: {str(e)}"}]
    
    def get_itinerary_posts(self, destination: str, limit: int = 5) -> List[Dict]:
        """
        Get itinerary-specific posts for a destination
        
        Args:
            destination: Destination name
            limit: Maximum number of itineraries to retrieve
            
        Returns:
            List of itinerary posts
        """
        if not self.reddit:
            return [{"error": "Reddit API not configured"}]
        
        try:
            search_query = f"{destination} itinerary"
            results = []
            
            # Search specifically in travel subreddits
            subreddit = self.reddit.subreddit('travel+solotravel+itineraries')
            
            for post in subreddit.search(search_query, limit=limit * 2):
                # Filter for posts that likely contain itineraries
                if any(keyword in post.title.lower() or keyword in post.selftext.lower()
                       for keyword in ['itinerary', 'day trip', 'guide', 'days in']):
                    
                    post_data = {
                        "title": post.title,
                        "text": post.selftext,
                        "subreddit": post.subreddit.display_name,
                        "score": post.score,
                        "url": f"https://reddit.com{post.permalink}",
                        "created_at": datetime.fromtimestamp(post.created_utc).isoformat(),
                        "top_comments": self._get_top_comments(post, 3),
                    }
                    results.append(post_data)
                
                if len(results) >= limit:
                    break
            
            return results
            
        except Exception as e:
            return [{"error": f"Failed to get itinerary posts: {str(e)}"}]
    
    def get_recommendations(self, destination: str, category: str = "general") -> List[Dict]:
        """
        Get specific recommendations for a destination
        
        Args:
            destination: Destination name
            category: Category of recommendations (food, hotels, activities, etc.)
            
        Returns:
            List of recommendation posts
        """
        if not self.reddit:
            return [{"error": "Reddit API not configured"}]
        
        try:
            search_query = f"{destination} {category} recommendations"
            results = []
            
            subreddit = self.reddit.subreddit('travel+solotravel+TravelHacks')
            
            for post in subreddit.search(search_query, limit=10):
                post_data = {
                    "title": post.title,
                    "text": post.selftext,
                    "category": category,
                    "score": post.score,
                    "url": f"https://reddit.com{post.permalink}",
                    "top_comments": self._get_top_comments(post, 5),
                }
                results.append(post_data)
            
            return results
            
        except Exception as e:
            return [{"error": f"Failed to get recommendations: {str(e)}"}]
    
    def _get_top_comments(self, post, limit: int = 5) -> List[Dict]:
        """Get top comments from a post"""
        try:
            post.comments.replace_more(limit=0)
            top_comments = []
            
            for comment in post.comments[:limit]:
                if hasattr(comment, 'body'):
                    top_comments.append({
                        "text": comment.body,
                        "score": comment.score,
                    })
            
            return top_comments
        except:
            return []


# Tool description for OpenAI function calling
reddit_tool_schema = {
    "type": "function",
    "function": {
        "name": "search_reddit_travel_info",
        "description": "Search Reddit for travel information, itineraries, and recommendations about destinations.",
        "parameters": {
            "type": "object",
            "properties": {
                "destination": {
                    "type": "string",
                    "description": "Destination name to search for"
                },
                "search_type": {
                    "type": "string",
                    "enum": ["general", "itinerary", "recommendations"],
                    "description": "Type of search to perform"
                },
                "category": {
                    "type": "string",
                    "description": "Category for recommendations (food, hotels, activities, etc.)"
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum number of results to return (default: 10)"
                }
            },
            "required": ["destination"]
        }
    }
}
