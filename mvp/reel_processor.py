"""
Instagram Reel Processor - Main Orchestration
Combines all processing modules to analyze Reels and generate itineraries
"""
import os
import logging
from typing import Dict, Optional
from pathlib import Path
import instaloader

from .config_mvp import ConfigMVP
from .audio_processor import AudioProcessor
from .vision_processor import VisionProcessor
from .entity_extractor import EntityExtractor
from .sentiment_analyzer import SentimentAnalyzer
from .gemini_itinerary import GeminiItineraryGenerator

logger = logging.getLogger(__name__)


class ReelProcessor:
    """Main processor for Instagram Reels"""
    
    def __init__(self, config: ConfigMVP):
        """Initialize reel processor with all components"""
        self.config = config
        
        # Initialize all processors
        self.audio_processor = AudioProcessor(config.google_credentials_path)
        self.vision_processor = VisionProcessor(config.google_credentials_path)
        self.entity_extractor = EntityExtractor()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.itinerary_generator = GeminiItineraryGenerator(config.google_ai_api_key)
        
        # Instagram loader
        self.insta_loader = instaloader.Instaloader(
            download_pictures=False,
            download_videos=True,
            download_video_thumbnails=False,
            download_geotags=False,
            download_comments=False,
            save_metadata=False,
            compress_json=False,
        )
        
        logger.info("ReelProcessor initialized successfully")
    
    def process_reel(self, reel_url: str, user_preferences: Dict, 
                    session_id: Optional[str] = None) -> Dict:
        """
        Main processing pipeline for Instagram Reels
        
        Args:
            reel_url: Instagram Reel URL
            user_preferences: User preferences dictionary
            session_id: Session ID for tracking
        
        Returns:
            Complete processing result with itinerary
        """
        logger.info(f"Starting reel processing: {reel_url}")
        
        try:
            # Step 1: Download the reel
            video_path = self._download_reel(reel_url)
            if not video_path:
                return {
                    'success': False,
                    'error': 'Failed to download Instagram Reel. Please check the URL or try uploading the video directly.'
                }
            
            # Step 2: Extract caption and metadata
            caption_data = self._extract_reel_metadata(reel_url)
            
            # Step 3: Process video if enabled
            extracted_insights = {}
            
            if self.config.enable_video_processing:
                # Audio transcription
                logger.info("Step 1/3: Transcribing audio...")
                audio_result = self.audio_processor.transcribe_video(video_path)
                extracted_insights['audio'] = audio_result
                
                # Visual analysis
                logger.info("Step 2/3: Analyzing video frames...")
                vision_result = self.vision_processor.analyze_video_frames(
                    video_path,
                    interval_seconds=self.config.frame_extraction_interval,
                    max_frames=self.config.max_frames_per_video
                )
                extracted_insights['vision'] = vision_result
            else:
                logger.info("Video processing disabled. Using caption only.")
                extracted_insights['audio'] = {'transcript': caption_data.get('caption', ''), 'success': False}
                extracted_insights['vision'] = {'success': False}
            
            # Step 4: Extract entities from all sources
            logger.info("Step 3/3: Extracting travel information...")
            combined_text = self._combine_text_sources(caption_data, extracted_insights)
            entities = self.entity_extractor.extract_from_multiple_sources(combined_text)
            extracted_insights['entities'] = entities
            
            # Step 5: Analyze sentiment and mood
            full_text = ' '.join(combined_text.values())
            sentiment = self.sentiment_analyzer.analyze_comprehensive(full_text)
            extracted_insights['sentiment'] = sentiment
            
            # Determine primary destination
            destination = self._determine_destination(entities, vision_result.get('landmarks', []) if self.config.enable_video_processing else [])
            
            # Step 6: Generate itinerary with Gemini Pro
            logger.info("Generating personalized itinerary...")
            itinerary_result = self.itinerary_generator.generate_itinerary(
                extracted_insights,
                user_preferences
            )
            
            # Cleanup downloaded video
            if video_path and os.path.exists(video_path):
                os.remove(video_path)
                logger.info("Cleaned up downloaded video")
            
            return {
                'success': True,
                'destination': destination,
                'itinerary': itinerary_result.get('itinerary'),
                'extracted_insights': {
                    'entities': entities,
                    'sentiment': sentiment,
                    'caption': caption_data.get('caption', ''),
                    'location': caption_data.get('location'),
                    'hashtags': caption_data.get('hashtags', [])
                },
                'processing_notes': {
                    'video_processed': self.config.enable_video_processing,
                    'audio_success': extracted_insights.get('audio', {}).get('success', False),
                    'vision_success': extracted_insights.get('vision', {}).get('success', False)
                }
            }
        
        except Exception as e:
            logger.error(f"Reel processing failed: {str(e)}", exc_info=True)
            return {
                'success': False,
                'error': str(e)
            }
    
    def _download_reel(self, reel_url: str) -> Optional[str]:
        """Download Instagram Reel video"""
        try:
            # Extract shortcode from URL
            shortcode = self._extract_shortcode(reel_url)
            if not shortcode:
                raise ValueError("Invalid Instagram URL")
            
            # Get post
            post = instaloader.Post.from_shortcode(
                self.insta_loader.context,
                shortcode
            )
            
            # Download video
            output_dir = Path(self.config.upload_folder)
            output_path = output_dir / f"{shortcode}.mp4"
            
            if post.is_video:
                self.insta_loader.download_post(post, target=str(output_dir))
                
                # Find the downloaded video
                for file in output_dir.glob(f"{shortcode}.*"):
                    if file.suffix in ['.mp4', '.mov']:
                        # Rename to standard format
                        standard_path = output_dir / f"{shortcode}.mp4"
                        if file != standard_path:
                            file.rename(standard_path)
                        logger.info(f"Video downloaded: {standard_path}")
                        return str(standard_path)
            
            logger.warning("No video found in post")
            return None
        
        except Exception as e:
            logger.error(f"Failed to download reel: {str(e)}")
            # Return None to indicate failure, not crash
            return None
    
    def _extract_reel_metadata(self, reel_url: str) -> Dict:
        """Extract caption, location, and other metadata"""
        try:
            shortcode = self._extract_shortcode(reel_url)
            post = instaloader.Post.from_shortcode(
                self.insta_loader.context,
                shortcode
            )
            
            return {
                'caption': post.caption or '',
                'location': post.location.name if post.location else None,
                'hashtags': post.caption_hashtags if post.caption else [],
                'likes': post.likes,
                'date': post.date_utc.isoformat()
            }
        
        except Exception as e:
            logger.error(f"Failed to extract metadata: {str(e)}")
            return {'caption': '', 'location': None, 'hashtags': []}
    
    def _extract_shortcode(self, url: str) -> Optional[str]:
        """Extract shortcode from Instagram URL"""
        import re
        patterns = [
            r'instagram.com/p/([A-Za-z0-9_-]+)',
            r'instagram.com/reel/([A-Za-z0-9_-]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        return None
    
    def _combine_text_sources(self, caption_data: Dict, insights: Dict) -> Dict:
        """Combine all text sources for entity extraction"""
        sources = {}
        
        # Caption
        if caption_data.get('caption'):
            sources['caption'] = caption_data['caption']
        
        # Audio transcript
        if insights.get('audio', {}).get('success'):
            sources['audio_transcript'] = insights['audio']['transcript']
        
        # Visual text
        if insights.get('vision', {}).get('success'):
            detected_text = insights['vision'].get('detected_text', [])
            if detected_text:
                sources['visual_text'] = ' '.join(detected_text)
        
        # Web entities from vision
        if insights.get('vision', {}).get('success'):
            web_entities = insights['vision'].get('web_entities', [])
            if web_entities:
                sources['web_entities'] = ' '.join([e.get('description', '') for e in web_entities])
        
        return sources
    
    def _determine_destination(self, entities: Dict, landmarks: list) -> str:
        """Determine primary destination from entities"""
        # Priority: landmarks > locations > default
        if landmarks and len(landmarks) > 0:
            return landmarks[0].get('name', 'Unknown Destination')
        
        locations = entities.get('locations', [])
        if locations:
            return locations[0]
        
        return 'Unknown Destination'


# Example usage
if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    
    logging.basicConfig(level=logging.INFO)
    
    config = ConfigMVP()
    processor = ReelProcessor(config)
    
    # Example processing
    test_url = "https://www.instagram.com/reel/EXAMPLE/"
    preferences = {
        'duration_days': 5,
        'budget': 'medium',
        'travel_style': 'adventure',
        'travelers': 2
    }
    
    result = processor.process_reel(test_url, preferences)
    print(f"Success: {result['success']}")
    if result['success']:
        print(f"Destination: {result['destination']}")
        print(f"Itinerary sections: {list(result['itinerary'].keys())}")
