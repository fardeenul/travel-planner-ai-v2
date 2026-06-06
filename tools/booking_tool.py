"""
Booking API integration handler
Integrates with various booking APIs for flights, hotels, and activities
"""
import requests
from typing import Dict, List, Optional
from datetime import datetime, timedelta
from config import config


class BookingAPIHandler:
    """Handler for various booking APIs"""
    
    def __init__(self):
        """Initialize API clients"""
        self.amadeus_token = None
        self.amadeus_token_expiry = None
    
    def search_flights(self, origin: str, destination: str, 
                      departure_date: str, return_date: Optional[str] = None,
                      adults: int = 1) -> Dict:
        """
        Search for flights using Amadeus API
        
        Args:
            origin: Origin airport code (e.g., 'JFK')
            destination: Destination airport code (e.g., 'LAX')
            departure_date: Departure date (YYYY-MM-DD)
            return_date: Return date (YYYY-MM-DD) for round trip
            adults: Number of adult passengers
            
        Returns:
            Flight search results
        """
        if not config.amadeus_api_key:
            return self._mock_flight_search(origin, destination, departure_date)
        
        try:
            # Get access token
            token = self._get_amadeus_token()
            if not token:
                return {"error": "Failed to authenticate with Amadeus API"}
            
            # Search flights
            url = "https://test.api.amadeus.com/v2/shopping/flight-offers"
            headers = {"Authorization": f"Bearer {token}"}
            params = {
                "originLocationCode": origin,
                "destinationLocationCode": destination,
                "departureDate": departure_date,
                "adults": adults,
                "max": 10
            }
            
            if return_date:
                params["returnDate"] = return_date
            
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            
            return self._format_flight_results(response.json())
            
        except Exception as e:
            return {"error": f"Flight search failed: {str(e)}"}
    
    def search_hotels(self, city_code: str, check_in: str, check_out: str,
                     adults: int = 1, rooms: int = 1) -> Dict:
        """
        Search for hotels using Amadeus API
        
        Args:
            city_code: City code (e.g., 'NYC', 'LON')
            check_in: Check-in date (YYYY-MM-DD)
            check_out: Check-out date (YYYY-MM-DD)
            adults: Number of adults
            rooms: Number of rooms
            
        Returns:
            Hotel search results
        """
        if not config.amadeus_api_key:
            return self._mock_hotel_search(city_code, check_in, check_out)
        
        try:
            token = self._get_amadeus_token()
            if not token:
                return {"error": "Failed to authenticate with Amadeus API"}
            
            # Search hotels
            url = "https://test.api.amadeus.com/v3/shopping/hotel-offers"
            headers = {"Authorization": f"Bearer {token}"}
            params = {
                "cityCode": city_code,
                "checkInDate": check_in,
                "checkOutDate": check_out,
                "adults": adults,
                "roomQuantity": rooms,
            }
            
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            
            return self._format_hotel_results(response.json())
            
        except Exception as e:
            return {"error": f"Hotel search failed: {str(e)}"}
    
    def search_activities(self, latitude: float, longitude: float, 
                         radius: int = 20) -> Dict:
        """
        Search for activities at a location
        
        Args:
            latitude: Location latitude
            longitude: Location longitude
            radius: Search radius in km
            
        Returns:
            Activity search results
        """
        if not config.amadeus_api_key:
            return self._mock_activity_search(latitude, longitude)
        
        try:
            token = self._get_amadeus_token()
            if not token:
                return {"error": "Failed to authenticate with Amadeus API"}
            
            url = "https://test.api.amadeus.com/v1/shopping/activities"
            headers = {"Authorization": f"Bearer {token}"}
            params = {
                "latitude": latitude,
                "longitude": longitude,
                "radius": radius,
            }
            
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            
            return self._format_activity_results(response.json())
            
        except Exception as e:
            return {"error": f"Activity search failed: {str(e)}"}
    
    def _get_amadeus_token(self) -> Optional[str]:
        """Get Amadeus API access token"""
        # Check if we have a valid cached token
        if self.amadeus_token and self.amadeus_token_expiry:
            if datetime.now() < self.amadeus_token_expiry:
                return self.amadeus_token
        
        try:
            url = "https://test.api.amadeus.com/v1/security/oauth2/token"
            data = {
                "grant_type": "client_credentials",
                "client_id": config.amadeus_api_key,
                "client_secret": config.amadeus_api_secret
            }
            
            response = requests.post(url, data=data)
            response.raise_for_status()
            
            result = response.json()
            self.amadeus_token = result["access_token"]
            # Token expires in seconds, cache for slightly less
            expires_in = result.get("expires_in", 1800)
            self.amadeus_token_expiry = datetime.now() + timedelta(seconds=expires_in - 60)
            
            return self.amadeus_token
            
        except Exception as e:
            print(f"Failed to get Amadeus token: {e}")
            return None
    
    def _format_flight_results(self, data: Dict) -> Dict:
        """Format flight results for agent consumption"""
        if "data" not in data:
            return {"flights": []}
        
        flights = []
        for offer in data["data"][:5]:  # Top 5 results
            try:
                itinerary = offer["itineraries"][0]
                segment = itinerary["segments"][0]
                
                flights.append({
                    "price": f"{offer['price']['total']} {offer['price']['currency']}",
                    "departure": segment["departure"]["iataCode"],
                    "arrival": segment["arrival"]["iataCode"],
                    "departure_time": segment["departure"]["at"],
                    "arrival_time": segment["arrival"]["at"],
                    "duration": itinerary["duration"],
                    "carrier": segment["carrierCode"],
                })
            except (KeyError, IndexError):
                continue
        
        return {"flights": flights}
    
    def _format_hotel_results(self, data: Dict) -> Dict:
        """Format hotel results for agent consumption"""
        if "data" not in data:
            return {"hotels": []}
        
        hotels = []
        for offer in data["data"][:10]:
            try:
                hotel = offer.get("hotel", {})
                offers = offer.get("offers", [{}])[0]
                
                hotels.append({
                    "name": hotel.get("name", "Unknown"),
                    "rating": hotel.get("rating"),
                    "price": f"{offers.get('price', {}).get('total', 'N/A')} {offers.get('price', {}).get('currency', '')}",
                    "description": hotel.get("description", {}).get("text", ""),
                })
            except (KeyError, IndexError):
                continue
        
        return {"hotels": hotels}
    
    def _format_activity_results(self, data: Dict) -> Dict:
        """Format activity results for agent consumption"""
        if "data" not in data:
            return {"activities": []}
        
        activities = []
        for activity in data["data"][:10]:
            try:
                activities.append({
                    "name": activity.get("name", "Unknown"),
                    "description": activity.get("shortDescription", ""),
                    "price": f"{activity.get('price', {}).get('amount', 'N/A')} {activity.get('price', {}).get('currencyCode', '')}",
                    "rating": activity.get("rating"),
                    "booking_link": activity.get("bookingLink", ""),
                })
            except (KeyError, IndexError):
                continue
        
        return {"activities": activities}
    
    # Mock functions for testing without API keys
    def _mock_flight_search(self, origin: str, destination: str, date: str) -> Dict:
        """Mock flight search for testing"""
        return {
            "flights": [
                {
                    "price": "$350 USD",
                    "departure": origin,
                    "arrival": destination,
                    "departure_time": f"{date}T08:00:00",
                    "arrival_time": f"{date}T11:30:00",
                    "duration": "PT3H30M",
                    "carrier": "AA"
                },
                {
                    "price": "$420 USD",
                    "departure": origin,
                    "arrival": destination,
                    "departure_time": f"{date}T14:00:00",
                    "arrival_time": f"{date}T17:30:00",
                    "duration": "PT3H30M",
                    "carrier": "DL"
                }
            ],
            "mock": True
        }
    
    def _mock_hotel_search(self, city: str, check_in: str, check_out: str) -> Dict:
        """Mock hotel search for testing"""
        return {
            "hotels": [
                {
                    "name": f"Grand Hotel {city}",
                    "rating": 4,
                    "price": "$150 USD per night",
                    "description": "Luxury hotel in city center"
                },
                {
                    "name": f"Budget Inn {city}",
                    "rating": 3,
                    "price": "$75 USD per night",
                    "description": "Affordable accommodation"
                }
            ],
            "mock": True
        }
    
    def _mock_activity_search(self, lat: float, lon: float) -> Dict:
        """Mock activity search for testing"""
        return {
            "activities": [
                {
                    "name": "City Walking Tour",
                    "description": "Explore the historic city center",
                    "price": "$25 USD",
                    "rating": 4.5
                },
                {
                    "name": "Museum Visit",
                    "description": "Visit the famous local museum",
                    "price": "$15 USD",
                    "rating": 4.8
                }
            ],
            "mock": True
        }


# Tool schemas for OpenAI function calling
booking_tool_schemas = [
    {
        "type": "function",
        "function": {
            "name": "search_flights",
            "description": "Search for flights between two locations",
            "parameters": {
                "type": "object",
                "properties": {
                    "origin": {"type": "string", "description": "Origin airport code (e.g., JFK)"},
                    "destination": {"type": "string", "description": "Destination airport code"},
                    "departure_date": {"type": "string", "description": "Departure date (YYYY-MM-DD)"},
                    "return_date": {"type": "string", "description": "Return date for round trip"},
                    "adults": {"type": "integer", "description": "Number of adult passengers"}
                },
                "required": ["origin", "destination", "departure_date"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_hotels",
            "description": "Search for hotels in a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city_code": {"type": "string", "description": "City code (e.g., NYC)"},
                    "check_in": {"type": "string", "description": "Check-in date (YYYY-MM-DD)"},
                    "check_out": {"type": "string", "description": "Check-out date (YYYY-MM-DD)"},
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
    }
]
