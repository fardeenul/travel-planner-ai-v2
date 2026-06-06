"""
Example usage scripts for the Travel Planner Agent
Demonstrates various ways to use the agent programmatically
"""
from trip_agent import TravelPlannerAgent


def example_1_simple_query():
    """Example 1: Simple destination query"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Simple Destination Query")
    print("="*60 + "\n")
    
    agent = TravelPlannerAgent()
    response = agent.chat("I want to plan a 5-day trip to Tokyo in March")
    print(response)


def example_2_instagram_inspired():
    """Example 2: Plan trip from Instagram content"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Instagram-Inspired Trip")
    print("="*60 + "\n")
    
    agent = TravelPlannerAgent()
    
    # First message: Share Instagram inspiration
    response1 = agent.chat(
        "I saw amazing travel content about Bali on Instagram. "
        "Can you help me understand what activities and places are popular there?"
    )
    print("Agent:", response1, "\n")
    
    # Second message: Request itinerary
    response2 = agent.chat(
        "Great! Can you create a 7-day itinerary for Bali with those activities? "
        "I'm traveling from Los Angeles, departing June 15th."
    )
    print("Agent:", response2, "\n")
    
    # Show final itinerary
    print("\n" + "-"*60)
    print("FINAL ITINERARY:")
    print("-"*60)
    print(agent.get_current_itinerary())


def example_3_reddit_recommendations():
    """Example 3: Get Reddit-based recommendations"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Reddit Recommendations")
    print("="*60 + "\n")
    
    agent = TravelPlannerAgent()
    
    response = agent.chat(
        "I'm planning a solo trip to Iceland. Can you search Reddit for "
        "recommended itineraries and must-see places? I have 10 days."
    )
    print("Agent:", response)


def example_4_complete_trip_planning():
    """Example 4: Complete trip with flights and hotels"""
    print("\n" + "="*60)
    print("EXAMPLE 4: Complete Trip Planning")
    print("="*60 + "\n")
    
    agent = TravelPlannerAgent()
    
    # Step 1: Initial request
    print("Step 1: Initial Request\n")
    response1 = agent.chat(
        "I want to plan a romantic 5-day trip to Paris for my anniversary. "
        "We're traveling from New York, and our budget is around $3000 total. "
        "We love art, good food, and romantic walks. Departing September 1st."
    )
    print("Agent:", response1, "\n")
    
    # Step 2: Request specific searches
    print("\nStep 2: Search for Options\n")
    response2 = agent.chat(
        "Can you search for flights from JFK to Paris CDG for September 1st, "
        "returning September 6th? Also find mid-range hotels in central Paris."
    )
    print("Agent:", response2, "\n")
    
    # Step 3: Finalize itinerary
    print("\nStep 3: Create Detailed Itinerary\n")
    response3 = agent.chat(
        "Perfect! Now create a detailed day-by-day itinerary with specific "
        "activities, restaurant recommendations, and transportation tips."
    )
    print("Agent:", response3, "\n")
    
    # Export itinerary
    print("\n" + "-"*60)
    print("Exporting itinerary...")
    if agent.export_itinerary("paris_trip.json"):
        print("✓ Itinerary saved to paris_trip.json")
    
    print("\n" + "-"*60)
    print("FINAL ITINERARY:")
    print("-"*60)
    print(agent.get_current_itinerary())


def example_5_multi_destination():
    """Example 5: Multi-destination trip"""
    print("\n" + "="*60)
    print("EXAMPLE 5: Multi-Destination Trip")
    print("="*60 + "\n")
    
    agent = TravelPlannerAgent()
    
    response = agent.chat(
        "I want to visit multiple cities in Europe: London (3 days), "
        "Paris (4 days), and Rome (3 days). I'm traveling from Boston, "
        "leaving July 1st. Can you help plan this trip including flights "
        "between cities and create itineraries for each?"
    )
    print("Agent:", response)


def example_6_budget_focused():
    """Example 6: Budget-focused trip planning"""
    print("\n" + "="*60)
    print("EXAMPLE 6: Budget-Focused Trip")
    print("="*60 + "\n")
    
    agent = TravelPlannerAgent()
    
    response = agent.chat(
        "I'm a college student with a $1500 budget for a 7-day trip. "
        "I love nature and hiking. Can you recommend an affordable destination "
        "and create a budget itinerary? I can travel from anywhere in the US."
    )
    print("Agent:", response)


def interactive_demo():
    """Interactive demo - chat with the agent"""
    print("\n" + "="*60)
    print("INTERACTIVE DEMO")
    print("="*60)
    print("Type your travel planning questions. Type 'done' to finish.\n")
    
    agent = TravelPlannerAgent()
    
    while True:
        user_input = input("You: ").strip()
        
        if user_input.lower() in ['done', 'exit', 'quit']:
            break
        
        if not user_input:
            continue
        
        response = agent.chat(user_input)
        print(f"\nAgent: {response}\n")
    
    print("\nFinal itinerary:")
    print(agent.get_current_itinerary())


if __name__ == "__main__":
    print("🌍 Travel Planner Agent - Example Usage")
    print("\nChoose an example to run:")
    print("1. Simple destination query")
    print("2. Instagram-inspired trip")
    print("3. Reddit recommendations")
    print("4. Complete trip planning (flights + hotels + itinerary)")
    print("5. Multi-destination trip")
    print("6. Budget-focused trip")
    print("7. Interactive demo")
    print("\nOr run all examples (enter 'all')")
    
    choice = input("\nEnter choice (1-7 or 'all'): ").strip()
    
    examples = {
        '1': example_1_simple_query,
        '2': example_2_instagram_inspired,
        '3': example_3_reddit_recommendations,
        '4': example_4_complete_trip_planning,
        '5': example_5_multi_destination,
        '6': example_6_budget_focused,
        '7': interactive_demo,
    }
    
    if choice.lower() == 'all':
        for i in range(1, 7):  # Run examples 1-6 (not interactive)
            examples[str(i)]()
            print("\n" + "="*60 + "\n")
    elif choice in examples:
        examples[choice]()
    else:
        print("Invalid choice. Please run again with a valid option.")
