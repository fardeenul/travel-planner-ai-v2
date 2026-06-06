# 🌍 Simple AI Travel Planner

A **lightweight, chat-based travel planning assistant** powered by OpenAI. Clean, modular, and easy to extend!

## ✨ Features

- 💬 **Chat Interface**: Natural conversation with AI travel agent
- 🎯 **Destination Recommendations**: Get personalized suggestions
- 📅 **Itinerary Generation**: Detailed day-by-day plans
- 🎨 **Activity Suggestions**: Tailored to your interests
- 💰 **Budget Awareness**: Cost estimates and planning
- 🎨 **Clean UI**: Modern, responsive web interface
- 🚀 **Lightweight**: Minimal dependencies, easy to deploy

## 🚀 Quick Start (5 Minutes)

### 1. Install Dependencies

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install packages
pip install -r requirements_simple.txt
```

### 2. Get OpenAI API Key

1. Go to: https://platform.openai.com/api-keys
2. Create a new API key
3. Copy it

### 3. Configure

Create a `.env` file:
```bash
OPENAI_API_KEY=your_openai_api_key_here
```

### 4. Run

**Option A: Command Line Chat**
```bash
python simple_travel_agent.py
```

**Option B: Web Interface**
```bash
python simple_web_app.py
```

Then open: http://localhost:5001

## 💬 Usage Examples

### Command Line Interface

```
🌍 AI Travel Planner - Chat Interface
I'm your AI travel planning assistant!

You: I want to plan a 7-day trip to Japan with a $3000 budget

Agent: Great choice! Japan is an amazing destination. Let me help you 
       plan an incredible 7-day itinerary within your $3000 budget...
       
       Day 1: Tokyo Arrival
       - Morning: Arrive at Narita Airport, take the N'EX train to Tokyo
       - Afternoon: Check into your hotel in Shinjuku...
       [detailed itinerary continues]

You: What are the best food experiences in Tokyo?

Agent: Tokyo is a food lover's paradise! Here are must-try experiences:
       1. Tsukiji Outer Market - Fresh sushi breakfast ($10-30)
       2. Ramen alley in Shibuya - Authentic ramen ($8-15)
       ...
```

### Web Interface

Simply type your questions naturally:
- "I need help choosing a beach destination"
- "Plan a 5-day romantic trip to Paris"
- "What activities can I do in New York with kids?"
- "Budget backpacking destinations in Southeast Asia"

## 🏗️ Project Structure

```
simple_travel_agent.py    # Core AI agent logic (modular, extensible)
simple_web_app.py         # Flask web server
templates/chat.html       # Chat interface UI
requirements_simple.txt   # Minimal dependencies
.env                      # Configuration (create this)
```

## 🎯 Key Features in Detail

### 1. Destination Recommendations
```python
from simple_travel_agent import TravelAgent

agent = TravelAgent()
recommendations = agent.get_destination_recommendations({
    'interests': 'beaches, water sports, nightlife',
    'budget': 'moderate',
    'dates': 'December',
    'style': 'adventurous'
})
```

### 2. Itinerary Generation
```python
itinerary = agent.generate_itinerary(
    destination='Barcelona',
    days=5,
    preferences={
        'budget': 'moderate',
        'interests': 'art, food, architecture',
        'style': 'balanced',
        'travelers': '2 people'
    }
)
```

### 3. Activity Suggestions
```python
activities = agent.get_activity_suggestions(
    destination='Tokyo',
    interests=['food', 'culture', 'technology', 'nightlife']
)
```

### 4. Natural Conversation
```python
# Just chat naturally!
response = agent.chat("I love hiking and photography. Where should I go?")
response = agent.chat("Tell me more about the weather there in June")
response = agent.chat("What's the best way to get around?")
```

## 🔧 Configuration

### Environment Variables

```bash
# .env file
OPENAI_API_KEY=your_key_here       # Required
OPENAI_MODEL=gpt-4-turbo-preview   # Optional (default)
PORT=5001                           # Optional (default)
FLASK_DEBUG=true                    # Optional (default for dev)
```

### Cost Estimates

Using GPT-4 Turbo:
- Input: $0.01 / 1K tokens
- Output: $0.03 / 1K tokens

Typical conversation:
- Simple query: ~500 tokens = $0.02
- Full itinerary: ~2000 tokens = $0.08
- 100 conversations: ~$5-10

## 🎨 Customization

### Change the AI Model

In `simple_travel_agent.py`:
```python
self.model = "gpt-3.5-turbo"  # Faster, cheaper
# or
self.model = "gpt-4-turbo-preview"  # Better quality (default)
```

### Customize System Prompt

Modify `self.system_prompt` in `TravelAgent.__init__()`:
```python
self.system_prompt = """You are a specialized adventure travel expert.
Focus on outdoor activities, eco-tourism, and off-the-beaten-path destinations..."""
```

### Add New Features

The code is modular and easy to extend:

```python
# Add a new method to TravelAgent class
def get_packing_list(self, destination: str, days: int, season: str) -> str:
    """Generate a packing list"""
    prompt = f"Create a packing list for {days} days in {destination} during {season}"
    return self.chat(prompt)

# Use it
agent = TravelAgent()
packing_list = agent.get_packing_list("Iceland", 7, "winter")
```

## 🌐 Web Interface Features

- **Real-time Chat**: Instant AI responses
- **Quick Actions**: One-click common queries
- **Conversation Reset**: Start fresh anytime
- **Mobile Responsive**: Works on all devices
- **Beautiful UI**: Modern gradient design
- **Easy to Use**: No learning curve

## 🚀 Deployment

### Local Development
```bash
python simple_web_app.py
```

### Production with Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 simple_web_app:app
```

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements_simple.txt .
RUN pip install -r requirements_simple.txt
COPY . .
CMD ["python", "simple_web_app.py"]
```

## 📊 API Endpoints

### POST /chat
Chat with the AI agent
```json
{
  "message": "Plan a trip to Paris"
}
```

### POST /quick-plan
Generate quick itinerary
```json
{
  "destination": "Rome",
  "days": 5,
  "budget": "moderate",
  "interests": ["art", "food"],
  "style": "cultural",
  "travelers": 2
}
```

### POST /destinations
Get destination recommendations
```json
{
  "interests": "beaches, nightlife",
  "budget": "moderate",
  "dates": "summer",
  "style": "relaxed"
}
```

### POST /activities
Get activity suggestions
```json
{
  "destination": "Tokyo",
  "interests": ["food", "culture", "shopping"]
}
```

## 🐛 Troubleshooting

**"OpenAI API key required"**
- Create `.env` file with your API key
- Make sure `.env` is in the same directory as the script

**"Module not found"**
```bash
pip install -r requirements_simple.txt
```

**Web interface not loading**
- Check if port 5001 is available
- Try: `PORT=8000 python simple_web_app.py`

**Slow responses**
- Using GPT-4 (high quality but slower)
- Switch to GPT-3.5-turbo for faster responses
- Reduce `max_tokens` in the code

## 🎯 Use Cases

### Personal Travel Planning
"I'm planning a honeymoon to Italy. Budget is $5000 for 10 days. We love food, art, and romantic scenery."

### Group Trips
"Plan a bachelor party in Vegas for 8 guys. Budget $1500 each for 3 days. Focus on nightlife and activities."

### Family Vacations
"Family of 4 (kids aged 8 and 12) want to visit theme parks in Orlando. 7 days, moderate budget."

### Solo Adventures
"Solo female traveler interested in hiking and photography. Safe destinations in Europe for 2 weeks under $3000?"

### Budget Backpacking
"College student with $2000 to travel Southeast Asia for a month. Need cheap accommodation and transportation tips."

## 🔮 Future Enhancements

Ideas for extending this base:
- [ ] Save conversations to database
- [ ] User authentication
- [ ] Share itineraries
- [ ] Export to PDF
- [ ] Multi-language support
- [ ] Integration with booking APIs
- [ ] Real-time price checks
- [ ] Weather forecasts
- [ ] Photo galleries
- [ ] User reviews and ratings

## 📝 License

Open source - use and modify as you like!

## 🙏 Acknowledgments

- Built with OpenAI's powerful GPT models
- Flask for the simple web framework
- Clean, maintainable Python code

---

**Simple. Powerful. Extensible.** ✈️

Start planning amazing trips in under 5 minutes!
