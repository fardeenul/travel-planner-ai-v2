"""
Itinerary builder tool
Constructs comprehensive travel itineraries from gathered information
"""
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import json


class ItineraryBuilder:
    """Build and format travel itineraries"""
    
    def __init__(self):
        self.current_itinerary = None
    
    def create_itinerary(self, destination: str, start_date: str, 
                        end_date: str, preferences: Optional[Dict] = None) -> Dict:
        """
        Create a new itinerary structure
        
        Args:
            destination: Main destination
            start_date: Trip start date (YYYY-MM-DD)
            end_date: Trip end date (YYYY-MM-DD)
            preferences: User preferences (budget, activities, etc.)
            
        Returns:
            Initialized itinerary structure
        """
        self.current_itinerary = {
            "destination": destination,
            "start_date": start_date,
            "end_date": end_date,
            "duration_days": self._calculate_duration(start_date, end_date),
            "preferences": preferences or {},
            "days": [],
            "flights": [],
            "accommodations": [],
            "activities": [],
            "budget_summary": {
                "total": 0,
                "flights": 0,
                "accommodation": 0,
                "activities": 0,
                "food": 0,
                "transportation": 0
            },
            "recommendations": [],
            "sources": []
        }
        return self.current_itinerary
    
    def add_flight(self, flight_data: Dict) -> None:
        """Add flight information to itinerary"""
        if self.current_itinerary:
            self.current_itinerary["flights"].append(flight_data)
            # Update budget if price available
            if "price" in flight_data:
                price_str = flight_data["price"].split()[0].replace("$", "").replace(",", "")
                try:
                    price = float(price_str)
                    self.current_itinerary["budget_summary"]["flights"] += price
                    self.current_itinerary["budget_summary"]["total"] += price
                except ValueError:
                    pass
    
    def add_accommodation(self, hotel_data: Dict, nights: int) -> None:
        """Add accommodation information to itinerary"""
        if self.current_itinerary:
            hotel_data["nights"] = nights
            self.current_itinerary["accommodations"].append(hotel_data)
            # Update budget
            if "price" in hotel_data:
                price_str = hotel_data["price"].split()[0].replace("$", "").replace(",", "")
                try:
                    price_per_night = float(price_str)
                    total_price = price_per_night * nights
                    self.current_itinerary["budget_summary"]["accommodation"] += total_price
                    self.current_itinerary["budget_summary"]["total"] += total_price
                except ValueError:
                    pass
    
    def add_daily_activities(self, day_number: int, activities: List[Dict]) -> None:
        """Add activities for a specific day"""
        if not self.current_itinerary:
            return
        
        # Ensure we have enough days
        while len(self.current_itinerary["days"]) < day_number:
            day_date = self._get_day_date(len(self.current_itinerary["days"]) + 1)
            self.current_itinerary["days"].append({
                "day": len(self.current_itinerary["days"]) + 1,
                "date": day_date,
                "activities": []
            })
        
        # Add activities to the day
        day_index = day_number - 1
        self.current_itinerary["days"][day_index]["activities"].extend(activities)
        
        # Update budget for activities
        for activity in activities:
            if "price" in activity:
                price_str = activity["price"].split()[0].replace("$", "").replace(",", "")
                try:
                    price = float(price_str)
                    self.current_itinerary["budget_summary"]["activities"] += price
                    self.current_itinerary["budget_summary"]["total"] += price
                except ValueError:
                    pass
    
    def add_recommendation(self, recommendation: Dict, source: str) -> None:
        """Add a recommendation from Instagram/Reddit"""
        if self.current_itinerary:
            recommendation["source"] = source
            self.current_itinerary["recommendations"].append(recommendation)
            
            if source not in self.current_itinerary["sources"]:
                self.current_itinerary["sources"].append(source)
    
    def generate_day_by_day_plan(self, activities_per_day: int = 3) -> List[Dict]:
        """
        Generate a day-by-day plan based on collected information
        
        Args:
            activities_per_day: Target number of activities per day
            
        Returns:
            List of daily plans
        """
        if not self.current_itinerary:
            return []
        
        duration = self.current_itinerary["duration_days"]
        
        # Create daily structure
        daily_plans = []
        for day in range(1, duration + 1):
            day_date = self._get_day_date(day)
            daily_plans.append({
                "day": day,
                "date": day_date,
                "morning": [],
                "afternoon": [],
                "evening": [],
                "meals": {
                    "breakfast": None,
                    "lunch": None,
                    "dinner": None
                },
                "notes": []
            })
        
        return daily_plans
    
    def format_itinerary_text(self) -> str:
        """Format itinerary as human-readable text"""
        if not self.current_itinerary:
            return "No itinerary created yet."
        
        output = []
        output.append(f"🌍 TRAVEL ITINERARY: {self.current_itinerary['destination']}")
        output.append("=" * 60)
        output.append(f"📅 Dates: {self.current_itinerary['start_date']} to {self.current_itinerary['end_date']}")
        output.append(f"⏱️  Duration: {self.current_itinerary['duration_days']} days")
        output.append("")
        
        # Flights
        if self.current_itinerary["flights"]:
            output.append("✈️  FLIGHTS")
            output.append("-" * 60)
            for flight in self.current_itinerary["flights"]:
                output.append(f"  {flight.get('departure', 'N/A')} → {flight.get('arrival', 'N/A')}")
                output.append(f"  Departure: {flight.get('departure_time', 'N/A')}")
                output.append(f"  Price: {flight.get('price', 'N/A')}")
                output.append("")
        
        # Accommodations
        if self.current_itinerary["accommodations"]:
            output.append("🏨 ACCOMMODATIONS")
            output.append("-" * 60)
            for hotel in self.current_itinerary["accommodations"]:
                output.append(f"  {hotel.get('name', 'N/A')}")
                output.append(f"  Rating: {'⭐' * int(hotel.get('rating', 0))} ({hotel.get('rating', 'N/A')})")
                output.append(f"  Price: {hotel.get('price', 'N/A')} x {hotel.get('nights', 0)} nights")
                output.append("")
        
        # Daily activities
        if self.current_itinerary["days"]:
            output.append("📋 DAILY ITINERARY")
            output.append("-" * 60)
            for day in self.current_itinerary["days"]:
                output.append(f"\nDay {day['day']} - {day['date']}")
                for activity in day["activities"]:
                    output.append(f"  • {activity.get('name', 'Activity')}")
                    if activity.get('description'):
                        output.append(f"    {activity['description']}")
                    if activity.get('price'):
                        output.append(f"    Price: {activity['price']}")
        
        # Recommendations
        if self.current_itinerary["recommendations"]:
            output.append("\n💡 RECOMMENDATIONS")
            output.append("-" * 60)
            for rec in self.current_itinerary["recommendations"][:5]:
                output.append(f"  • {rec.get('title', rec.get('name', 'Recommendation'))}")
                output.append(f"    Source: {rec.get('source', 'Unknown')}")
                if rec.get("text"):
                    text_preview = rec["text"][:100] + "..." if len(rec["text"]) > 100 else rec["text"]
                    output.append(f"    {text_preview}")
                output.append("")
        
        # Budget summary
        output.append("\n💰 BUDGET SUMMARY")
        output.append("-" * 60)
        budget = self.current_itinerary["budget_summary"]
        output.append(f"  Flights:        ${budget['flights']:.2f}")
        output.append(f"  Accommodation:  ${budget['accommodation']:.2f}")
        output.append(f"  Activities:     ${budget['activities']:.2f}")
        output.append(f"  {'─' * 40}")
        output.append(f"  TOTAL:          ${budget['total']:.2f}")
        
        return "\n".join(output)
    
    def export_json(self, filename: str) -> bool:
        """Export itinerary to JSON file"""
        if not self.current_itinerary:
            return False
        
        try:
            with open(filename, 'w') as f:
                json.dump(self.current_itinerary, f, indent=2)
            return True
        except Exception as e:
            print(f"Failed to export itinerary: {e}")
            return False
    
    def _calculate_duration(self, start_date: str, end_date: str) -> int:
        """Calculate trip duration in days"""
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        return (end - start).days + 1
    
    def _get_day_date(self, day_number: int) -> str:
        """Get the actual date for a day number"""
        if not self.current_itinerary:
            return ""
        
        start = datetime.strptime(self.current_itinerary["start_date"], "%Y-%m-%d")
        day_date = start + timedelta(days=day_number - 1)
        return day_date.strftime("%Y-%m-%d")


# Tool schema for OpenAI function calling
itinerary_tool_schema = {
    "type": "function",
    "function": {
        "name": "build_itinerary",
        "description": "Build and format a travel itinerary with flights, accommodations, and daily activities.",
        "parameters": {
            "type": "object",
            "properties": {
                "destination": {
                    "type": "string",
                    "description": "Main destination"
                },
                "start_date": {
                    "type": "string",
                    "description": "Trip start date (YYYY-MM-DD)"
                },
                "end_date": {
                    "type": "string",
                    "description": "Trip end date (YYYY-MM-DD)"
                },
                "preferences": {
                    "type": "object",
                    "description": "User preferences for the trip"
                }
            },
            "required": ["destination", "start_date", "end_date"]
        }
    }
}
