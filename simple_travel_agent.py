"""
Simple AI Travel Planner using OpenAI Agent SDK
Chat-based interface for personalized travel planning
"""
import os
from typing import Dict, List, Optional
from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()


class TravelAgent:
    """AI Travel Planning Agent with OpenAI"""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the travel agent"""
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("OpenAI API key required. Set OPENAI_API_KEY in .env")
        
        self.client = OpenAI(api_key=self.api_key)
        self.model = "gpt-4-turbo-preview"
        self.conversation_history = []
        
        # System prompt for travel planning
        self.system_prompt = """You are an expert travel planning assistant. Your role is to help users plan amazing trips by:

1. Understanding their travel preferences (destination, dates, budget, interests)
2. Recommending destinations based on their interests and budget
3. Suggesting activities and attractions tailored to their preferences
4. Creating detailed day-by-day itineraries
5. Providing practical travel tips and advice

Be friendly, enthusiastic, and helpful. Ask clarifying questions if needed.
Provide specific, actionable recommendations with approximate costs when relevant.
Consider factors like travel time, opening hours, and realistic daily activities."""
        
        self._initialize_conversation()
    
    def _initialize_conversation(self):
        """Initialize conversation with system prompt"""
        self.conversation_history = [
            {"role": "system", "content": self.system_prompt}
        ]
    
    def chat(self, user_message: str) -> str:
        """
        Send a message and get response from the AI travel agent
        
        Args:
            user_message: User's input message
            
        Returns:
            AI agent's response
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Get response from OpenAI
        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.conversation_history,
            temperature=0.8,
            max_tokens=2000
        )
        
        # Extract assistant's reply
        assistant_message = response.choices[0].message.content
        
        # Add to conversation history
        self.conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })
        
        return assistant_message
    
    def get_destination_recommendations(self, preferences: Dict) -> str:
        """Get destination recommendations based on preferences"""
        prompt = f"""Based on these preferences, recommend 3-5 destinations:
- Interests: {preferences.get('interests', 'general tourism')}
- Budget: {preferences.get('budget', 'moderate')}
- Travel dates: {preferences.get('dates', 'flexible')}
- Travel style: {preferences.get('style', 'balanced')}

For each destination, provide:
1. Why it's a good match
2. Approximate budget needed
3. Best time to visit
4. Top 3 must-see attractions"""
        
        return self.chat(prompt)
    
    def get_activity_suggestions(self, destination: str, interests: List[str]) -> str:
        """Get activity suggestions for a destination"""
        interests_str = ", ".join(interests)
        prompt = f"""Suggest 10-15 activities and attractions in {destination} for someone interested in: {interests_str}

For each activity, include:
- Name and brief description
- Why it matches their interests
- Approximate cost
- How much time to allocate
- Best time to visit"""
        
        return self.chat(prompt)
    
    def generate_itinerary(self, destination: str, days: int, preferences: Dict) -> str:
        """Generate a detailed day-by-day itinerary"""
        prompt = f"""Create a detailed {days}-day itinerary for {destination} with these preferences:
- Budget: {preferences.get('budget', 'moderate')}
- Interests: {preferences.get('interests', 'general tourism')}
- Travel style: {preferences.get('style', 'balanced')}
- Travelers: {preferences.get('travelers', '2 people')}

For each day, provide:
- Morning activities (with times)
- Lunch recommendations
- Afternoon activities
- Dinner recommendations
- Evening plans
- Daily budget estimate
- Transportation tips
- Insider tips

Make it realistic and well-paced with time for rest and spontaneity."""
        
        return self.chat(prompt)
    
    def reset_conversation(self):
        """Reset the conversation history"""
        self._initialize_conversation()
    
    def get_conversation_summary(self) -> str:
        """Get a summary of the conversation"""
        if len(self.conversation_history) <= 1:
            return "No conversation yet."
        
        messages = [msg for msg in self.conversation_history if msg["role"] != "system"]
        summary = f"Conversation has {len(messages)} messages:\n\n"
        
        for i, msg in enumerate(messages, 1):
            role = "You" if msg["role"] == "user" else "Agent"
            content = msg["content"][:100] + "..." if len(msg["content"]) > 100 else msg["content"]
            summary += f"{i}. {role}: {content}\n"
        
        return summary


def main():
    """Interactive command-line interface"""
    print("🌍 AI Travel Planner - Chat Interface")
    print("=" * 60)
    print("I'm your AI travel planning assistant!")
    print("Tell me about your travel plans, and I'll help you create")
    print("the perfect itinerary.\n")
    print("Commands:")
    print("  'exit' or 'quit' - End conversation")
    print("  'reset' - Start a new conversation")
    print("  'summary' - View conversation summary")
    print("=" * 60)
    print()
    
    try:
        agent = TravelAgent()
    except ValueError as e:
        print(f"❌ Error: {e}")
        print("\nPlease set your OpenAI API key:")
        print("1. Create a .env file")
        print("2. Add: OPENAI_API_KEY=your_key_here")
        return
    
    print("Agent: Hi! I'm ready to help you plan an amazing trip!")
    print("       Tell me about your travel preferences:\n")
    print("       • Where would you like to go? (or need destination ideas?)")
    print("       • When are you planning to travel?")
    print("       • What's your budget?")
    print("       • What are your interests?\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("\nAgent: Safe travels! Come back anytime you need help planning a trip! ✈️")
                break
            
            if user_input.lower() == 'reset':
                agent.reset_conversation()
                print("\nAgent: Conversation reset! Let's start fresh. What trip are you planning?\n")
                continue
            
            if user_input.lower() == 'summary':
                print("\n" + agent.get_conversation_summary() + "\n")
                continue
            
            # Get agent response
            print("\nAgent: ", end="", flush=True)
            response = agent.chat(user_input)
            print(response + "\n")
            
        except KeyboardInterrupt:
            print("\n\nAgent: Goodbye! Happy travels! 👋")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    main()

