"""
AI Travel Planner Flask Application
Main web application for Instagram-integrated travel planning
"""
import os
from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from dotenv import load_dotenv
import logging

from mvp.database import Database, init_database
from mvp.reel_processor import ReelProcessor
from mvp.config_mvp import ConfigMVP

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
CORS(app)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize configuration
config = ConfigMVP()

# Initialize database
db = Database(config.database_path)
init_database(db)

# Initialize reel processor
reel_processor = ReelProcessor(config)


@app.route('/')
def index():
    """Main landing page"""
    return render_template('index.html')


@app.route('/process-reel', methods=['POST'])
def process_reel():
    """
    Process an Instagram Reel and generate travel itinerary
    
    Expected JSON payload:
    {
        "reel_url": "https://instagram.com/reel/...",
        "duration_days": 5,
        "budget": "medium",
        "travel_style": "adventure",
        "travelers": 2
    }
    """
    try:
        data = request.json
        reel_url = data.get('reel_url')
        
        if not reel_url:
            return jsonify({'error': 'Instagram Reel URL is required'}), 400
        
        # Validate URL
        if not ('instagram.com/reel/' in reel_url or 'instagram.com/p/' in reel_url):
            return jsonify({'error': 'Invalid Instagram Reel URL'}), 400
        
        # Extract user preferences
        user_preferences = {
            'duration_days': data.get('duration_days', 5),
            'budget': data.get('budget', 'medium'),
            'travel_style': data.get('travel_style', 'balanced'),
            'travelers': data.get('travelers', 1),
            'interests': data.get('interests', [])
        }
        
        # Get or create session ID
        session_id = session.get('session_id')
        if not session_id:
            session_id = db.create_user_session(reel_url)
            session['session_id'] = session_id
        
        logger.info(f"Processing reel: {reel_url} for session: {session_id}")
        
        # Process the reel (this may take time)
        result = reel_processor.process_reel(
            reel_url=reel_url,
            user_preferences=user_preferences,
            session_id=session_id
        )
        
        if result.get('success'):
            # Save itinerary to database
            itinerary_id = db.save_itinerary(
                session_id=session_id,
                reel_url=reel_url,
                destination=result.get('destination', 'Unknown'),
                duration_days=user_preferences['duration_days'],
                generated_content=result.get('itinerary'),
                extracted_insights=result.get('extracted_insights')
            )
            
            return jsonify({
                'success': True,
                'itinerary_id': itinerary_id,
                'itinerary': result.get('itinerary'),
                'extracted_insights': result.get('extracted_insights'),
                'destination': result.get('destination')
            })
        else:
            return jsonify({
                'success': False,
                'error': result.get('error', 'Failed to process reel')
            }), 500
    
    except Exception as e:
        logger.error(f"Error processing reel: {str(e)}", exc_info=True)
        return jsonify({
            'success': False,
            'error': f'An error occurred: {str(e)}'
        }), 500


@app.route('/itinerary/<int:itinerary_id>', methods=['GET'])
def get_itinerary(itinerary_id):
    """Get a specific itinerary by ID"""
    try:
        itinerary = db.get_itinerary(itinerary_id)
        
        if itinerary:
            return jsonify({
                'success': True,
                'itinerary': itinerary
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Itinerary not found'
            }), 404
    
    except Exception as e:
        logger.error(f"Error fetching itinerary: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/my-itineraries', methods=['GET'])
def my_itineraries():
    """Get all itineraries for current session"""
    try:
        session_id = session.get('session_id')
        
        if not session_id:
            return jsonify({
                'success': True,
                'itineraries': []
            })
        
        itineraries = db.get_session_itineraries(session_id)
        
        return jsonify({
            'success': True,
            'itineraries': itineraries
        })
    
    except Exception as e:
        logger.error(f"Error fetching itineraries: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'version': '1.0.0-mvp',
        'features': {
            'video_processing': config.enable_video_processing,
            'reddit_integration': config.enable_reddit_integration,
            'affiliate_links': config.enable_affiliate_links
        }
    })


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Ensure data directory exists
    os.makedirs('data', exist_ok=True)
    os.makedirs('uploads', exist_ok=True)
    
    # Run the application
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'false').lower() == 'true'
    
    logger.info(f"Starting AI Travel Planner MVP on port {port}")
    app.run(host='0.0.0.0', port=port, debug=debug)
