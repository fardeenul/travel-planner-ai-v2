"""
Named Entity Recognition Module
Extracts travel-related entities from text using spaCy
"""
import logging
from typing import Dict, List, Set
import re

try:
    import spacy
    SPACY_AVAILABLE = True
except ImportError:
    SPACY_AVAILABLE = False
    logging.warning("spaCy not available. Install: pip install spacy && python -m spacy download en_core_web_sm")

logger = logging.getLogger(__name__)


class EntityExtractor:
    """Extract travel-related entities from text"""
    
    def __init__(self):
        """Initialize entity extractor with spaCy"""
        self.nlp = None
        
        if SPACY_AVAILABLE:
            try:
                self.nlp = spacy.load("en_core_web_sm")
                logger.info("spaCy model loaded successfully")
            except OSError:
                logger.warning("spaCy model not found. Run: python -m spacy download en_core_web_sm")
        
        # Travel-specific keywords
        self.travel_activities = {
            'hiking', 'trekking', 'swimming', 'diving', 'snorkeling', 'surfing',
            'skiing', 'snowboarding', 'sightseeing', 'shopping', 'dining',
            'exploring', 'visiting', 'touring', 'cruising', 'sailing',
            'camping', 'backpacking', 'food tour', 'wine tasting', 'museum',
            'beach', 'mountain', 'temple', 'church', 'mosque', 'palace',
            'castle', 'park', 'garden', 'market', 'festival', 'nightlife'
        }
        
        self.accommodation_types = {
            'hotel', 'hostel', 'resort', 'villa', 'apartment', 'airbnb',
            'guesthouse', 'bed and breakfast', 'b&b', 'lodge', 'motel',
            'inn', 'boutique hotel', 'luxury hotel', 'budget hotel'
        }
        
        self.transportation = {
            'flight', 'plane', 'train', 'bus', 'car', 'taxi', 'uber',
            'boat', 'ferry', 'cruise', 'metro', 'subway', 'tram',
            'bicycle', 'scooter', 'motorcycle', 'walking'
        }
        
        # Common location abbreviations
        self.location_abbrev = {
            'NYC': 'New York City',
            'LA': 'Los Angeles',
            'SF': 'San Francisco',
            'DC': 'Washington DC',
            'UK': 'United Kingdom',
            'UAE': 'United Arab Emirates',
            'USA': 'United States',
        }
    
    def extract_entities(self, text: str) -> Dict:
        """
        Extract travel entities from text
        
        Args:
            text: Input text to analyze
        
        Returns:
            Dictionary with categorized entities
        """
        if not self.nlp:
            logger.warning("spaCy not available. Using basic extraction.")
            return self._basic_extraction(text)
        
        try:
            doc = self.nlp(text)
            
            # Extract entities by type
            locations = set()
            organizations = set()
            activities = set()
            accommodations = set()
            transport = set()
            
            # NER entities
            for ent in doc.ents:
                if ent.label_ in ['GPE', 'LOC', 'FAC']:  # Geopolitical, Location, Facility
                    locations.add(ent.text)
                elif ent.label_ == 'ORG':
                    organizations.add(ent.text)
            
            # Extract activities and keywords
            text_lower = text.lower()
            
            for activity in self.travel_activities:
                if activity in text_lower:
                    activities.add(activity)
            
            for accom in self.accommodation_types:
                if accom in text_lower:
                    accommodations.add(accom)
            
            for trans in self.transportation:
                if trans in text_lower:
                    transport.add(trans)
            
            # Expand abbreviations
            expanded_locations = set()
            for loc in locations:
                if loc.upper() in self.location_abbrev:
                    expanded_locations.add(self.location_abbrev[loc.upper()])
                else:
                    expanded_locations.add(loc)
            
            # Extract noun phrases that might be destinations
            noun_phrases = set()
            for chunk in doc.noun_chunks:
                if len(chunk.text.split()) <= 3:  # Short phrases only
                    noun_phrases.add(chunk.text)
            
            return {
                'locations': list(expanded_locations),
                'organizations': list(organizations),
                'activities': list(activities),
                'accommodations': list(accommodations),
                'transportation': list(transport),
                'noun_phrases': list(noun_phrases)[:20],  # Limit noun phrases
                'success': True
            }
        
        except Exception as e:
            logger.error(f"Entity extraction failed: {str(e)}")
            return self._basic_extraction(text)
    
    def _basic_extraction(self, text: str) -> Dict:
        """Basic keyword-based extraction fallback"""
        text_lower = text.lower()
        
        activities = [act for act in self.travel_activities if act in text_lower]
        accommodations = [acc for acc in self.accommodation_types if acc in text_lower]
        transport = [trans for trans in self.transportation if trans in text_lower]
        
        # Simple location extraction (capitalized words)
        words = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', text)
        locations = list(set(words))[:10]
        
        return {
            'locations': locations,
            'organizations': [],
            'activities': activities,
            'accommodations': accommodations,
            'transportation': transport,
            'noun_phrases': [],
            'success': False,
            'method': 'basic'
        }
    
    def extract_from_multiple_sources(self, sources: Dict) -> Dict:
        """
        Extract entities from multiple text sources and combine
        
        Args:
            sources: Dictionary with keys as source names and values as text
        
        Returns:
            Combined entity extraction results
        """
        combined = {
            'locations': set(),
            'organizations': set(),
            'activities': set(),
            'accommodations': set(),
            'transportation': set(),
            'noun_phrases': set()
        }
        
        for source_name, text in sources.items():
            if not text:
                continue
            
            logger.info(f"Extracting entities from: {source_name}")
            result = self.extract_entities(text)
            
            for key in combined.keys():
                if key in result:
                    combined[key].update(result[key])
        
        # Convert sets to lists and sort
        return {
            key: sorted(list(values))
            for key, values in combined.items()
        }
    
    def categorize_entities(self, entities: Dict) -> Dict:
        """
        Categorize extracted entities for itinerary building
        
        Args:
            entities: Extracted entities dictionary
        
        Returns:
            Categorized entities with confidence scores
        """
        # Determine primary destination
        locations = entities.get('locations', [])
        primary_destination = locations[0] if locations else None
        
        # Categorize activities
        active_activities = []
        relaxed_activities = []
        cultural_activities = []
        
        for activity in entities.get('activities', []):
            if activity in ['hiking', 'trekking', 'skiing', 'surfing', 'diving']:
                active_activities.append(activity)
            elif activity in ['beach', 'spa', 'relaxing']:
                relaxed_activities.append(activity)
            elif activity in ['museum', 'temple', 'church', 'palace', 'market']:
                cultural_activities.append(activity)
        
        return {
            'primary_destination': primary_destination,
            'secondary_destinations': locations[1:] if len(locations) > 1 else [],
            'active_activities': active_activities,
            'relaxed_activities': relaxed_activities,
            'cultural_activities': cultural_activities,
            'preferred_accommodation': entities.get('accommodations', []),
            'transportation_modes': entities.get('transportation', [])
        }


# Example usage
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    extractor = EntityExtractor()
    
    sample_text = """
    I'm planning a trip to Paris, France. I want to visit the Eiffel Tower,
    go museum hopping at the Louvre, and enjoy some wine tasting. I'll stay
    at a boutique hotel near the Champs-Élysées and take the metro around the city.
    """
    
    result = extractor.extract_entities(sample_text)
    print("Extracted Entities:")
    for key, value in result.items():
        print(f"  {key}: {value}")
