"""
Vision Processing Module
Analyzes video frames using Google Cloud Vision AI to detect travel-related content
"""
import os
import logging
from typing import List, Dict, Optional
import cv2
from pathlib import Path

try:
    from google.cloud import vision
    GOOGLE_VISION_AVAILABLE = True
except ImportError:
    GOOGLE_VISION_AVAILABLE = False
    logging.warning("Google Cloud Vision not available. Install: pip install google-cloud-vision")

logger = logging.getLogger(__name__)


class VisionProcessor:
    """Process video frames for travel content detection"""
    
    def __init__(self, credentials_path: Optional[str] = None):
        """Initialize vision processor"""
        self.credentials_path = credentials_path
        self.client = None
        
        if GOOGLE_VISION_AVAILABLE and credentials_path:
            os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = credentials_path
            self.client = vision.ImageAnnotatorClient()
    
    def extract_frames(self, video_path: str, interval_seconds: int = 3, 
                      max_frames: int = 15) -> List[str]:
        """
        Extract keyframes from video
        
        Args:
            video_path: Path to video file
            interval_seconds: Extract frame every N seconds
            max_frames: Maximum number of frames to extract
        
        Returns:
            List of paths to extracted frame images
        """
        try:
            cap = cv2.VideoCapture(video_path)
            fps = cap.get(cv2.CAP_PROP_FPS)
            frame_interval = int(fps * interval_seconds)
            
            frame_paths = []
            frame_count = 0
            extracted_count = 0
            
            # Create frames directory
            output_dir = Path(video_path).parent / 'frames'
            output_dir.mkdir(exist_ok=True)
            
            while cap.isOpened() and extracted_count < max_frames:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Extract frame at intervals
                if frame_count % frame_interval == 0:
                    frame_path = output_dir / f"frame_{extracted_count:03d}.jpg"
                    cv2.imwrite(str(frame_path), frame)
                    frame_paths.append(str(frame_path))
                    extracted_count += 1
                
                frame_count += 1
            
            cap.release()
            logger.info(f"Extracted {len(frame_paths)} frames from video")
            return frame_paths
        
        except Exception as e:
            logger.error(f"Failed to extract frames: {str(e)}")
            return []
    
    def analyze_frame(self, image_path: str) -> Dict:
        """
        Analyze a single frame using Google Cloud Vision AI
        
        Args:
            image_path: Path to image file
        
        Returns:
            Dictionary with detected features
        """
        if not self.client:
            logger.warning("Google Vision client not initialized. Using mock analysis.")
            return self._mock_analyze_frame(image_path)
        
        try:
            # Read image
            with open(image_path, 'rb') as image_file:
                content = image_file.read()
            
            image = vision.Image(content=content)
            
            # Perform multiple types of detection
            response_landmark = self.client.landmark_detection(image=image)
            response_label = self.client.label_detection(image=image)
            response_text = self.client.text_detection(image=image)
            response_web = self.client.web_detection(image=image)
            
            # Extract landmarks
            landmarks = []
            for landmark in response_landmark.landmark_annotations:
                landmarks.append({
                    'name': landmark.description,
                    'confidence': landmark.score,
                    'locations': [
                        {
                            'latitude': loc.lat_lng.latitude,
                            'longitude': loc.lat_lng.longitude
                        }
                        for loc in landmark.locations
                    ]
                })
            
            # Extract labels (activities, objects)
            labels = []
            for label in response_label.label_annotations:
                labels.append({
                    'description': label.description,
                    'confidence': label.score
                })
            
            # Extract text
            texts = []
            if response_text.text_annotations:
                full_text = response_text.text_annotations[0].description
                texts.append(full_text)
            
            # Extract web entities (related places/businesses)
            web_entities = []
            if response_web.web_detection.web_entities:
                for entity in response_web.web_detection.web_entities[:5]:
                    web_entities.append({
                        'description': entity.description,
                        'score': entity.score
                    })
            
            return {
                'landmarks': landmarks,
                'labels': labels,
                'texts': texts,
                'web_entities': web_entities,
                'success': True
            }
        
        except Exception as e:
            logger.error(f"Frame analysis failed: {str(e)}")
            return {
                'landmarks': [],
                'labels': [],
                'texts': [],
                'web_entities': [],
                'success': False,
                'error': str(e)
            }
    
    def analyze_video_frames(self, video_path: str, interval_seconds: int = 3,
                           max_frames: int = 15, cleanup: bool = True) -> Dict:
        """
        Extract frames and analyze for travel content
        
        Args:
            video_path: Path to video file
            interval_seconds: Frame extraction interval
            max_frames: Maximum frames to analyze
            cleanup: Delete extracted frames after analysis
        
        Returns:
            Aggregated analysis results
        """
        try:
            # Extract frames
            frame_paths = self.extract_frames(video_path, interval_seconds, max_frames)
            
            if not frame_paths:
                return {
                    'success': False,
                    'error': 'Failed to extract frames'
                }
            
            # Analyze each frame
            all_landmarks = []
            all_labels = []
            all_texts = []
            all_web_entities = []
            
            for frame_path in frame_paths:
                logger.info(f"Analyzing frame: {frame_path}")
                result = self.analyze_frame(frame_path)
                
                if result.get('success'):
                    all_landmarks.extend(result.get('landmarks', []))
                    all_labels.extend(result.get('labels', []))
                    all_texts.extend(result.get('texts', []))
                    all_web_entities.extend(result.get('web_entities', []))
            
            # Aggregate and deduplicate results
            aggregated = self._aggregate_results(
                all_landmarks, all_labels, all_texts, all_web_entities
            )
            
            # Cleanup
            if cleanup:
                for frame_path in frame_paths:
                    if os.path.exists(frame_path):
                        os.remove(frame_path)
                # Remove frames directory if empty
                frames_dir = Path(frame_paths[0]).parent
                if frames_dir.exists() and not list(frames_dir.iterdir()):
                    frames_dir.rmdir()
            
            return {
                'success': True,
                **aggregated
            }
        
        except Exception as e:
            logger.error(f"Video frame analysis failed: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _aggregate_results(self, landmarks: List, labels: List, 
                          texts: List, web_entities: List) -> Dict:
        """Aggregate and deduplicate detection results"""
        # Deduplicate landmarks
        landmark_dict = {}
        for lm in landmarks:
            name = lm['name']
            if name not in landmark_dict or lm['confidence'] > landmark_dict[name]['confidence']:
                landmark_dict[name] = lm
        
        # Aggregate labels by description
        label_dict = {}
        for label in labels:
            desc = label['description']
            if desc not in label_dict:
                label_dict[desc] = {'description': desc, 'confidence': 0, 'count': 0}
            label_dict[desc]['confidence'] += label['confidence']
            label_dict[desc]['count'] += 1
        
        # Average confidence for labels
        for desc in label_dict:
            label_dict[desc]['confidence'] /= label_dict[desc]['count']
        
        # Sort labels by confidence
        top_labels = sorted(
            label_dict.values(),
            key=lambda x: x['confidence'],
            reverse=True
        )[:20]
        
        # Deduplicate web entities
        entity_dict = {}
        for entity in web_entities:
            desc = entity.get('description', '')
            if desc and (desc not in entity_dict or entity['score'] > entity_dict[desc]['score']):
                entity_dict[desc] = entity
        
        return {
            'landmarks': list(landmark_dict.values()),
            'labels': top_labels,
            'detected_text': list(set(texts)),
            'web_entities': list(entity_dict.values())[:10],
            'total_frames_analyzed': len(landmarks) // max(1, len(landmark_dict))
        }
    
    def _mock_analyze_frame(self, image_path: str) -> Dict:
        """Mock frame analysis for testing"""
        logger.info("Using mock frame analysis (Google Vision API not configured)")
        return {
            'landmarks': [{'name': 'Mock Landmark', 'confidence': 0.9}],
            'labels': [
                {'description': 'Travel', 'confidence': 0.95},
                {'description': 'Tourism', 'confidence': 0.90}
            ],
            'texts': ['Mock text detection'],
            'web_entities': [{'description': 'Mock Entity', 'score': 0.85}],
            'success': False,
            'mock': True
        }


# Example usage
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    # Example: Analyze video frames
    processor = VisionProcessor()
    result = processor.analyze_video_frames("sample_video.mp4")
    print(f"Landmarks: {result.get('landmarks')}")
    print(f"Labels: {result.get('labels')[:5]}")
