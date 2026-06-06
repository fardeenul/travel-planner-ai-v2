# 🌍 Travel Planner Agent

An intelligent AI agent that helps plan amazing trips by extracting inspiration from Instagram/Reels and Reddit, searching for flights and hotels, and creating comprehensive travel itineraries.

## ✨ Features

- **Instagram/Reels Content Extraction**: Analyze travel posts and reels to extract destinations, activities, and inspiration
- **Reddit Travel Community Mining**: Scrape travel tips, recommendations, and itineraries from Reddit's travel communities
- **Flight & Hotel Search**: Integration with booking APIs (Amadeus) to find flights, hotels, and activities
- **Intelligent Itinerary Builder**: Create day-by-day itineraries with activities, meals, and budget estimates
- **Multi-Source Recommendations**: Combines information from multiple sources for comprehensive trip planning
- **Budget Tracking**: Automatic budget calculation and tracking

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.8 or higher
- OpenAI API key
- (Optional) Reddit API credentials
- (Optional) Amadeus API credentials for live booking searches

### 2. Installation

```bash
# Clone or navigate to your project directory
cd "TRAVEL PLANNER OPENAI"

# Create a virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Optional - for Reddit integration
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret
REDDIT_USER_AGENT=TravelPlannerBot/1.0

# Optional - for live booking searches
AMADEUS_API_KEY=your_amadeus_api_key
AMADEUS_API_SECRET=your_amadeus_api_secret
```

### 4. Run the Agent

```bash
python trip_agent.py
```

## 📖 Usage Examples

### Example 1: Plan from Instagram Inspiration

```
You: I saw this amazing Instagram reel about Bali: https://instagram.com/p/ABC123
     Can you help me plan a 5-day trip there?

Agent: I'll analyze that Instagram content and create a trip plan for you!
       [Agent extracts information and creates itinerary]
```

### Example 2: Get Reddit Recommendations

```
You: I'm planning a trip to Tokyo in March. Can you search Reddit for 
     itineraries and recommendations?

Agent: Let me search Reddit's travel communities for Tokyo recommendations...
       [Agent finds and summarizes relevant Reddit posts]
```

### Example 3: Complete Trip Planning

```
You: Plan a 7-day trip to Paris from New York, departing December 1st, 
     budget-friendly options preferred

Agent: I'll help you plan your Paris trip! Let me:
       1. Search for flights from JFK to CDG
       2. Find budget hotels in Paris
       3. Get recommendations from Reddit
       4. Create a day-by-day itinerary
       [Agent orchestrates multiple tools and creates complete plan]
```

### Special Commands

- `show` - Display current itinerary
- `export` - Save itinerary to `itinerary.json`
- `exit` - Quit the application

## 🛠️ Project Structure

```
TRAVEL PLANNER OPENAI/
├── trip_agent.py           # Main agent orchestration
├── config.py               # Configuration management
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore             # Git ignore rules
├── README.md              # This file
└── tools/                 # Modular tool implementations
    ├── __init__.py
    ├── instagram_tool.py  # Instagram content extraction
    ├── reddit_tool.py     # Reddit scraping
    ├── booking_tool.py    # Booking API integration
    └── itinerary_tool.py  # Itinerary building
```

## 🔧 Configuration Options

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | ✅ Yes | OpenAI API key for agent |
| `REDDIT_CLIENT_ID` | ⭕ Optional | Reddit API client ID |
| `REDDIT_CLIENT_SECRET` | ⭕ Optional | Reddit API secret |
| `AMADEUS_API_KEY` | ⭕ Optional | Amadeus API key for bookings |
| `AMADEUS_API_SECRET` | ⭕ Optional | Amadeus API secret |
| `DEBUG_MODE` | ⭕ Optional | Enable debug logging |

### Model Configuration

Edit `config.py` to change the OpenAI model:

```python
openai_model: str = Field(default="gpt-4-turbo")
```

Supported models:
- `gpt-4-turbo` (recommended)
- `gpt-4`
- `gpt-3.5-turbo` (faster, less capable)

## 📚 API Integrations

### Instagram

Uses `instaloader` library to extract content. No API key required for public posts.

**Limitations:**
- May require login for some content
- Rate limiting applies

### Reddit

Uses PRAW (Python Reddit API Wrapper).

**Setup:**
1. Go to https://www.reddit.com/prefs/apps
2. Create an app (script type)
3. Copy client ID and secret to `.env`

### Amadeus (Travel Booking)

Uses Amadeus self-service APIs for flights, hotels, and activities.

**Setup:**
1. Register at https://developers.amadeus.com
2. Create an app
3. Copy API key and secret to `.env`

**Note:** Without API keys, mock data will be used for testing.

## 🎯 Advanced Usage

### Programmatic Use

```python
from trip_agent import TravelPlannerAgent

# Initialize agent
agent = TravelPlannerAgent()

# Chat with agent
response = agent.chat("Plan a 3-day trip to Barcelona")
print(response)

# Get current itinerary
itinerary = agent.get_current_itinerary()
print(itinerary)

# Export itinerary
agent.export_itinerary("my_trip.json")
```

### Custom Tool Development

Create new tools by adding files to `tools/` directory:

```python
# tools/my_custom_tool.py
class MyCustomTool:
    def my_function(self, param: str) -> dict:
        # Your logic here
        return {"result": "data"}

# Add to tools/__init__.py
from .my_custom_tool import MyCustomTool
```

## 🐛 Troubleshooting

### Common Issues

**"OPENAI_API_KEY is required"**
- Ensure `.env` file exists with valid OpenAI API key

**Instagram extraction fails**
- Some content may require authentication
- Try using different posts or reducing max_posts

**Reddit API not working**
- Check Reddit credentials in `.env`
- Ensure Reddit app is properly configured

**Mock data appears instead of real bookings**
- Add Amadeus API credentials to `.env`
- Verify credentials are correct

## 🤝 Contributing

Contributions welcome! Areas for improvement:

- Additional booking API integrations (Booking.com, Skyscanner)
- Enhanced Instagram authentication
- More sophisticated itinerary optimization
- UI/Web interface
- Database storage for itineraries

## 📝 License

This project is for educational and personal use.

## 🙏 Acknowledgments

Built with:
- [OpenAI API](https://openai.com/api/) - AI agent orchestration
- [Instaloader](https://instaloader.github.io/) - Instagram content extraction
- [PRAW](https://praw.readthedocs.io/) - Reddit API wrapper
- [Amadeus API](https://developers.amadeus.com/) - Travel booking APIs

## 📞 Support

For issues or questions:
1. Check troubleshooting section above
2. Review API documentation for specific integrations
3. Enable DEBUG_MODE=true in .env for detailed logs

---

**Happy travels! 🌎✈️🏖️**
