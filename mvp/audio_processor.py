"""
Audio Processing Module
Extracts and transcribes audio from Instagram Reels using Google Cloud Speech-to-Text
"""
import os
import logging
from typing import Optional
import subprocess
from pathlib import Path

try:
    from google.cloud import speech_v1 as speech
    GOOGLE_SPEECH_AVAILABLE = True
except ImportError:
    GOOGLE_SPEECH_AVAILABLE = False
    logging.warning("Google Cloud Speech not available. Install: pip install google-cloud-speech")

logger = logging.getLogger(__name__)


class AudioProcessor:
    """Process audio from video files"""
    
    def __init__(self, credentials_path: Optional[str] = None):
        """Initialize audio processor"""
        self.credentials_path = credentials_path
        self.client = None
        
        if GOOGLE_SPEECH_AVAILABLE and credentials_path:
            os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = credentials_path
            self.client = speech.SpeechClient()
    
    def extract_audio_from_video(self, video_path: str, output_path: Optional[str] = None) -> str:
        """
        Extract audio from video file using ffmpeg
        
        Args:
            video_path: Path to video file
            output_path: Path for output audio file (optional)
        
        Returns:
            Path to extracted audio file
        """
        if not output_path:
            output_path = video_path.replace('.mp4', '_audio.wav')
        
        try:
            # Use ffmpeg to extract audio
            cmd = [
                'ffmpeg',
                '-i', video_path,
                '-vn',  # No video
                '-acodec', 'pcm_s16le',  # 16-bit PCM audio
                '-ar', '16000',  # 16kHz sample rate
                '-ac', '1',  # Mono audio
                '-y',  # Overwrite output
                output_path
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=True
            )
            
            logger.info(f"Audio extracted successfully: {output_path}")
            return output_path
        
        except subprocess.CalledProcessError as e:
            logger.error(f"Failed to extract audio: {e.stderr}")
            raise Exception(f"Audio extraction failed: {str(e)}")
        
        except FileNotFoundError:
            raise Exception(
                "ffmpeg not found. Please install ffmpeg:\n"
                "  macOS: brew install ffmpeg\n"
                "  Ubuntu: sudo apt install ffmpeg\n"
                "  Windows: Download from https://ffmpeg.org/download.html"
            )
    
    def transcribe_audio(self, audio_path: str) -> dict:
        """
        Transcribe audio using Google Cloud Speech-to-Text
        
        Args:
            audio_path: Path to audio file
        
        Returns:
            Dictionary with transcription and confidence
        """
        if not self.client:
            logger.warning("Google Speech client not initialized. Using mock transcription.")
            return self._mock_transcribe(audio_path)
        
        try:
            # Read audio file
            with open(audio_path, 'rb') as audio_file:
                content = audio_file.read()
            
            # Configure speech recognition
            audio = speech.RecognitionAudio(content=content)
            config = speech.RecognitionConfig(
                encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
                sample_rate_hertz=16000,
                language_code='en-US',
                enable_automatic_punctuation=True,
                enable_word_time_offsets=False,
                model='default'
            )
            
            # Perform transcription
            logger.info("Transcribing audio with Google Speech-to-Text...")
            response = self.client.recognize(config=config, audio=audio)
            
            # Extract results
            transcripts = []
            confidences = []
            
            for result in response.results:
                alternative = result.alternatives[0]
                transcripts.append(alternative.transcript)
                confidences.append(alternative.confidence)
            
            full_transcript = ' '.join(transcripts)
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0.0
            
            logger.info(f"Transcription complete. Confidence: {avg_confidence:.2f}")
            
            return {
                'transcript': full_transcript,
                'confidence': avg_confidence,
                'success': True
            }
        
        except Exception as e:
            logger.error(f"Transcription failed: {str(e)}")
            return {
                'transcript': '',
                'confidence': 0.0,
                'success': False,
                'error': str(e)
            }
    
    def transcribe_audio_long_running(self, audio_path: str, gcs_uri: Optional[str] = None) -> dict:
        """
        Transcribe long audio files (>1 minute) using async recognition
        
        Args:
            audio_path: Path to audio file
            gcs_uri: Google Cloud Storage URI (for files >10MB)
        
        Returns:
            Dictionary with transcription and confidence
        """
        if not self.client:
            logger.warning("Google Speech client not initialized. Using mock transcription.")
            return self._mock_transcribe(audio_path)
        
        try:
            # For long-running operations, we typically use GCS
            # For MVP, we'll use standard recognize for simplicity
            file_size = os.path.getsize(audio_path) / (1024 * 1024)  # Size in MB
            
            if file_size > 10:
                logger.warning(f"Audio file is {file_size:.1f}MB. For files >10MB, upload to GCS and use gcs_uri")
            
            # Use standard recognition for MVP
            return self.transcribe_audio(audio_path)
        
        except Exception as e:
            logger.error(f"Long-running transcription failed: {str(e)}")
            return {
                'transcript': '',
                'confidence': 0.0,
                'success': False,
                'error': str(e)
            }
    
    def transcribe_video(self, video_path: str, cleanup: bool = True) -> dict:
        """
        Extract audio from video and transcribe in one step
        
        Args:
            video_path: Path to video file
            cleanup: Whether to delete extracted audio file after transcription
        
        Returns:
            Dictionary with transcription results
        """
        try:
            # Extract audio
            audio_path = self.extract_audio_from_video(video_path)
            
            # Transcribe
            result = self.transcribe_audio(audio_path)
            
            # Cleanup
            if cleanup and os.path.exists(audio_path):
                os.remove(audio_path)
                logger.info(f"Cleaned up audio file: {audio_path}")
            
            return result
        
        except Exception as e:
            logger.error(f"Video transcription failed: {str(e)}")
            return {
                'transcript': '',
                'confidence': 0.0,
                'success': False,
                'error': str(e)
            }
    
    def _mock_transcribe(self, audio_path: str) -> dict:
        """Mock transcription for testing without API"""
        logger.info("Using mock transcription (Google Speech API not configured)")
        return {
            'transcript': "This is a mock transcription. Configure Google Cloud credentials for real transcription.",
            'confidence': 0.0,
            'success': False,
            'mock': True
        }


# Example usage
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    # Example: Transcribe a video
    processor = AudioProcessor()
    result = processor.transcribe_video("sample_video.mp4")
    print(f"Transcript: {result['transcript']}")
    print(f"Confidence: {result['confidence']}")
