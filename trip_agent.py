"""
Travel Planner Agent - Main orchestration file
Uses OpenAI SDK to coordinate travel planning with custom tools
"""
import json
from openai import OpenAI
from config import config, validate_config
from tools import InstagramExtractor, RedditScraper, BookingAPIHandler, ItineraryBuilder


class TravelPlannerAgent:
    """Main agent that orchestrates travel planning"""
    
    def __init__(self):
        """Initialize the agent with OpenAI client and tools"""
        validate_config()
        
        self.client = OpenAI(api_key=config.openai_api_key)
        self.model = config.openai_model
        
        # Initialize tools
        self.instagram = InstagramExtractor()
        self.reddit = RedditScraper()
        self.booking = BookingAPIHandler()
        self.itinerary = ItineraryBuilder()
        
        # Agent instructions
        self.system_instructions = """
You are an expert travel planning assistant. Your role is to help users plan amazing trips by:

1. Extracting travel inspiration from Instagram/Reels and Reddit posts
2. Researching destinations and gathering recommendations from travel communities
3. Finding and comparing flight, hotel, and activity options
4. Creating comprehensive day-by-day itineraries
5. Providing budget estimates and practical travel tips

You have access to tools for:
- Instagram content extraction (travel posts, reels, and profiles)
- Reddit travel community scraping (itineraries, recommendations, tips)
- Flight, hotel, and activity booking searches
- Itinerary building and formatting

Always:
- Ask clarifying questions if trip details are unclear
- Provide multiple options when available
- Include budget information
- Cite sources (Instagram posts, Reddit threads) when making recommendations
- Consider practical factors like travel time, rest periods, and realistic daily activities
- Be enthusiastic and helpful!

When creating itineraries:
- Balance activities with rest time
- Group nearby attractions together
- Consider opening hours and best visiting times
- Include meal recommendations
- Provide transportation tips
"""
        
        self.conversation_history = [
            {"role": "system", "content": self.system_instructions}
        ]
    
    def chat(self, user_message: str) -> str:
        """
        Process a user message and return agent response
        
        Args:
            user_message: User's input message
            
        Returns:
            Agent's response
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Get agent response with function calling
        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.conversation_history,
            tools=self._get_tools(),
            tool_choice="auto"
        )
        
        # Process response and handle function calls
        response_message = response.choices[0].message
        
        # Handle function calls
        if response_message.tool_calls:
            # Add assistant message to history
            self.conversation_history.append({
                "role": "assistant",
                "content": response_message.content,
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments
                        }
                    }
                    for tc in response_message.tool_calls
                ]
            })
            
            # Execute function calls
            for tool_call in response_message.tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments)
                
                # Execute the function
                function_response = self._execute_function(function_name, function_args)
                
                # Add function response to conversation
                self.conversation_history.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(function_response)
                })
            
            # Get final response after function execution
            final_response = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history
            )
            
            final_message = final_response.choices[0].message.content
            self.conversation_history.append({
                "role": "assistant",
                "content": final_message
            })
            
            return final_message
        
        else:
            # No function calls, just return the response
            assistant_message = response_message.content
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            return assistant_message
    
    def _execute_function(self, function_name: str, arguments: dict) -> dict:
        """Execute a function based on its name"""
        
        # Instagram functions
        if function_name == "extract_instagram_content":
            if "url" in arguments:
                return self.instagram.extract_from_url(arguments["url"])
            elif "username" in arguments:
                return {
                    "posts": self.instagram.extract_from_username(
                        arguments["username"],
                        arguments.get("max_posts", 10)
                    )
                }
        
        # Reddit functions
        elif function_name == "search_reddit_travel_info":
            destination = arguments["destination"]
            search_type = arguments.get("search_type", "general")
            
            if search_type == "itinerary":
                return {"posts": self.reddit.get_itinerary_posts(
                    destination,
                    arguments.get("limit", 5)
                )}
            elif search_type == "recommendations":
                return {"posts": self.reddit.get_recommendations(
                    destination,
                    arguments.get("category", "general")
                )}
            else:
                return {"posts": self.reddit.search_destination(
                    destination,
                    arguments.get("limit", 10)
                )}
        
        # Booking functions
        elif function_name == "search_flights":
            return self.booking.search_flights(
                arguments["origin"],
                arguments["destination"],
                arguments["departure_date"],
                arguments.get("return_date"),
                arguments.get("adults", 1)
            )
        
        elif function_name == "search_hotels":
            return self.booking.search_hotels(
                arguments["city_code"],
                arguments["check_in"],
                arguments["check_out"],
                arguments.get("adults", 1),
                arguments.get("rooms", 1)
            )
        
        elif function_name == "search_activities":
            return self.booking.search_activities(
                arguments["latitude"],
                arguments["longitude"],
                arguments.get("radius", 20)
            )
        
        # Itinerary functions
        elif function_name == "build_itinerary":
            return self.itinerary.create_itinerary(
                arguments["destination"],
                arguments["start_date"],
                arguments["end_date"],
                arguments.get("preferences")
            )
        
        return {"error": f"Unknown function: {function_name}"}
    
    def _get_tools(self) -> list:
        """Get tool definitions for OpenAI function calling"""
        return [
            {
                "type": "function",
                "function": {
                    "name": "extract_instagram_content",
                    "description": "Extract travel information from Instagram posts or Reels",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "url": {"type": "string", "description": "Instagram post/Reel URL"},
                            "username": {"type": "string", "description": "Instagram username"},
                            "max_posts": {"type": "integer", "description": "Max posts to analyze"}
                        }
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "search_reddit_travel_info",
                    "description": "Search Reddit for travel information and recommendations",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "destination": {"type": "string", "description": "Destination name"},
                            "search_type": {
                                "type": "string",
                                "enum": ["general", "itinerary", "recommendations"],
                                "description": "Type of search"
                            },
                            "category": {"type": "string", "description": "Category for recommendations"},
                            "limit": {"type": "integer", "description": "Max results"}
                        },
                        "required": ["destination"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "search_flights",
                    "description": "Search for flights",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "origin": {"type": "string", "description": "Origin airport code"},
                            "destination": {"type": "string", "description": "Destination airport code"},
                            "departure_date": {"type": "string", "description": "Departure date (YYYY-MM-DD)"},
                            "return_date": {"type": "string", "description": "Return date"},
                            "adults": {"type": "integer", "description": "Number of adults"}
                        },
                        "required": ["origin", "destination", "departure_date"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "search_hotels",
                    "description": "Search for hotels",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "city_code": {"type": "string", "description": "City code"},
                            "check_in": {"type": "string", "description": "Check-in date"},
                            "check_out": {"type": "string", "description": "Check-out date"},
                            "adults": {"type": "integer", "description": "Number of adults"},
                            "rooms": {"type": "integer", "description": "Number of rooms"}
                        },
                        "required": ["city_code", "check_in", "check_out"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "search_activities",
                    "description": "Search for activities at a location",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "latitude": {"type": "number", "description": "Location latitude"},
                            "longitude": {"type": "number", "description": "Location longitude"},
                            "radius": {"type": "integer", "description": "Search radius in km"}
                        },
                        "required": ["latitude", "longitude"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "build_itinerary",
                    "description": "Build a travel itinerary",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "destination": {"type": "string", "description": "Main destination"},
                            "start_date": {"type": "string", "description": "Start date (YYYY-MM-DD)"},
                            "end_date": {"type": "string", "description": "End date (YYYY-MM-DD)"},
                            "preferences": {"type": "object", "description": "User preferences"}
                        },
                        "required": ["destination", "start_date", "end_date"]
                    }
                }
            }
        ]
    
    def get_current_itinerary(self) -> str:
        """Get the current itinerary as formatted text"""
        return self.itinerary.format_itinerary_text()
    
    def export_itinerary(self, filename: str = "itinerary.json") -> bool:
        """Export current itinerary to file"""
        return self.itinerary.export_json(filename)


def main():
    """Main function for interactive agent"""
    print("🌍 Travel Planner Agent")
    print("=" * 60)
    print("I'm your AI travel planning assistant!")
    print("I can help you plan trips by analyzing Instagram/Reddit content,")
    print("searching for flights and hotels, and creating detailed itineraries.")
    print("\nType 'exit' to quit, 'export' to save your itinerary, or 'show' to see current itinerary.")
    print("=" * 60)
    print()
    
    agent = TravelPlannerAgent()
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() == 'exit':
                print("\n👋 Happy travels!")
                break
            
            if user_input.lower() == 'show':
                print("\n" + agent.get_current_itinerary() + "\n")
                continue
            
            if user_input.lower() == 'export':
                if agent.export_itinerary():
                    print("✓ Itinerary exported to itinerary.json\n")
                else:
                    print("✗ No itinerary to export yet\n")
                continue
            
            # Get agent response
            print("\nAgent: ", end="", flush=True)
            response = agent.chat(user_input)
            print(response + "\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 Happy travels!")
            break
        except Exception as e:
            print(f"\n✗ Error: {e}\n")
            if config.debug_mode:
                import traceback
                traceback.print_exc()


if __name__ == "__main__":
    main()
