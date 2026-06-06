"""
Simple Web Interface for AI Travel Planner
Lightweight Flask app with chat interface
"""
from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import os
from dotenv import load_dotenv
import secrets
from simple_travel_agent import TravelAgent

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', secrets.token_hex(16))
CORS(app)

# Store agent instances per session (in production, use Redis or similar)
agents = {}


def get_agent():
    """Get or create travel agent for current session"""
    session_id = session.get('session_id')
    
    if not session_id:
        session_id = secrets.token_hex(16)
        session['session_id'] = session_id
    
    if session_id not in agents:
        agents[session_id] = TravelAgent()
    
    return agents[session_id]


@app.route('/')
def index():
    """Main chat interface"""
    return render_template('chat.html')


@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.json
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Message is required'}), 400
        
        agent = get_agent()
        response = agent.chat(user_message)
        
        return jsonify({
            'success': True,
            'response': response
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/quick-plan', methods=['POST'])
def quick_plan():
    """Quick itinerary generation from form data"""
    try:
        data = request.json
        
        destination = data.get('destination', '')
        days = data.get('days', 5)
        budget = data.get('budget', 'moderate')
        interests = data.get('interests', [])
        style = data.get('style', 'balanced')
        travelers = data.get('travelers', 2)
        
        if not destination:
            return jsonify({'error': 'Destination is required'}), 400
        
        agent = get_agent()
        
        preferences = {
            'budget': budget,
            'interests': ', '.join(interests) if interests else 'general sightseeing',
            'style': style,
            'travelers': f'{travelers} {"person" if travelers == 1 else "people"}'
        }
        
        response = agent.generate_itinerary(destination, days, preferences)
        
        return jsonify({
            'success': True,
            'itinerary': response
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/destinations', methods=['POST'])
def get_destinations():
    """Get destination recommendations"""
    try:
        data = request.json
        
        preferences = {
            'interests': data.get('interests', ''),
            'budget': data.get('budget', 'moderate'),
            'dates': data.get('dates', 'flexible'),
            'style': data.get('style', 'balanced')
        }
        
        agent = get_agent()
        recommendations = agent.get_destination_recommendations(preferences)
        
        return jsonify({
            'success': True,
            'recommendations': recommendations
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/activities', methods=['POST'])
def get_activities():
    """Get activity suggestions for a destination"""
    try:
        data = request.json
        
        destination = data.get('destination', '')
        interests = data.get('interests', [])
        
        if not destination:
            return jsonify({'error': 'Destination is required'}), 400
        
        agent = get_agent()
        activities = agent.get_activity_suggestions(destination, interests)
        
        return jsonify({
            'success': True,
            'activities': activities
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/reset', methods=['POST'])
def reset():
    """Reset conversation"""
    try:
        session_id = session.get('session_id')
        if session_id and session_id in agents:
            agents[session_id].reset_conversation()
        
        return jsonify({'success': True})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/health')
def health():
    """Health check"""
    return jsonify({
        'status': 'healthy',
        'version': '1.0-simple'
    })


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5001))
    debug = os.getenv('FLASK_DEBUG', 'true').lower() == 'true'
    
    print("🌍 Simple AI Travel Planner")
    print(f"📍 Running on http://localhost:{port}")
    print("💬 Chat-based travel planning interface")
    print()
    
    app.run(host='0.0.0.0', port=port, debug=debug)

