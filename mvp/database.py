"""
SQLite Database Manager for Travel Planner MVP
Simple file-based database for storing itineraries and user data
"""
import sqlite3
import json
import uuid
from datetime import datetime
from typing import Dict, List, Optional
import logging

logger = logging.getLogger(__name__)


class Database:
    """SQLite database manager"""
    
    def __init__(self, db_path: str = 'data/travel_planner.db'):
        """Initialize database connection"""
        self.db_path = db_path
        self.conn = None
    
    def connect(self):
        """Create database connection"""
        if not self.conn:
            self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
            self.conn.row_factory = sqlite3.Row  # Enable dict-like access
        return self.conn
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            self.conn = None
    
    def execute(self, query: str, params: tuple = ()):
        """Execute a query"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        return cursor
    
    def fetchone(self, query: str, params: tuple = ()):
        """Fetch single row"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(query, params)
        return cursor.fetchone()
    
    def fetchall(self, query: str, params: tuple = ()):
        """Fetch all rows"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(query, params)
        return cursor.fetchall()
    
    # User Sessions
    def create_user_session(self, reel_url: str) -> str:
        """Create a new user session"""
        session_id = str(uuid.uuid4())
        query = """
            INSERT INTO user_sessions (session_id, reel_url, processing_status, created_at)
            VALUES (?, ?, ?, ?)
        """
        self.execute(query, (session_id, reel_url, 'pending', datetime.now().isoformat()))
        return session_id
    
    def update_session_status(self, session_id: str, status: str):
        """Update session processing status"""
        query = "UPDATE user_sessions SET processing_status = ? WHERE session_id = ?"
        self.execute(query, (status, session_id))
    
    # Itineraries
    def save_itinerary(self, session_id: str, reel_url: str, destination: str,
                      duration_days: int, generated_content: Dict, 
                      extracted_insights: Dict = None) -> int:
        """Save a generated itinerary"""
        query = """
            INSERT INTO itineraries 
            (session_id, reel_url, destination, duration_days, generated_content, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        cursor = self.execute(
            query,
            (session_id, reel_url, destination, duration_days,
             json.dumps(generated_content), datetime.now().isoformat())
        )
        itinerary_id = cursor.lastrowid
        
        # Save extracted insights if provided
        if extracted_insights:
            self.save_extracted_insights(itinerary_id, extracted_insights)
        
        return itinerary_id
    
    def get_itinerary(self, itinerary_id: int) -> Optional[Dict]:
        """Get itinerary by ID"""
        query = "SELECT * FROM itineraries WHERE itinerary_id = ?"
        row = self.fetchone(query, (itinerary_id,))
        
        if row:
            return {
                'itinerary_id': row['itinerary_id'],
                'session_id': row['session_id'],
                'reel_url': row['reel_url'],
                'destination': row['destination'],
                'duration_days': row['duration_days'],
                'generated_content': json.loads(row['generated_content']),
                'created_at': row['created_at']
            }
        return None
    
    def get_session_itineraries(self, session_id: str) -> List[Dict]:
        """Get all itineraries for a session"""
        query = "SELECT * FROM itineraries WHERE session_id = ? ORDER BY created_at DESC"
        rows = self.fetchall(query, (session_id,))
        
        itineraries = []
        for row in rows:
            itineraries.append({
                'itinerary_id': row['itinerary_id'],
                'reel_url': row['reel_url'],
                'destination': row['destination'],
                'duration_days': row['duration_days'],
                'created_at': row['created_at']
            })
        return itineraries
    
    # Extracted Insights
    def save_extracted_insights(self, itinerary_id: int, insights: Dict):
        """Save extracted insights from video processing"""
        for source_type, data in insights.items():
            query = """
                INSERT INTO extracted_insights 
                (itinerary_id, source_type, extracted_data, created_at)
                VALUES (?, ?, ?, ?)
            """
            self.execute(
                query,
                (itinerary_id, source_type, json.dumps(data), datetime.now().isoformat())
            )
    
    def get_extracted_insights(self, itinerary_id: int) -> Dict:
        """Get all extracted insights for an itinerary"""
        query = "SELECT * FROM extracted_insights WHERE itinerary_id = ?"
        rows = self.fetchall(query, (itinerary_id,))
        
        insights = {}
        for row in rows:
            insights[row['source_type']] = json.loads(row['extracted_data'])
        
        return insights
    
    # Cache Management
    def get_cached_result(self, reel_url: str) -> Optional[Dict]:
        """Get cached processing result for a reel URL"""
        query = """
            SELECT * FROM itineraries 
            WHERE reel_url = ? 
            ORDER BY created_at DESC 
            LIMIT 1
        """
        row = self.fetchone(query, (reel_url,))
        
        if row:
            # Check if cache is still valid (within 24 hours)
            created_at = datetime.fromisoformat(row['created_at'])
            age_hours = (datetime.now() - created_at).total_seconds() / 3600
            
            if age_hours < 24:
                return self.get_itinerary(row['itinerary_id'])
        
        return None


def init_database(db: Database):
    """Initialize database schema"""
    conn = db.connect()
    cursor = conn.cursor()
    
    # User Sessions table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_sessions (
            session_id TEXT PRIMARY KEY,
            reel_url TEXT,
            processing_status TEXT,
            created_at TEXT
        )
    """)
    
    # Itineraries table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS itineraries (
            itinerary_id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT,
            reel_url TEXT,
            destination TEXT,
            duration_days INTEGER,
            generated_content TEXT,
            created_at TEXT,
            FOREIGN KEY (session_id) REFERENCES user_sessions(session_id)
        )
    """)
    
    # Extracted Insights table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS extracted_insights (
            insight_id INTEGER PRIMARY KEY AUTOINCREMENT,
            itinerary_id INTEGER,
            source_type TEXT,
            extracted_data TEXT,
            created_at TEXT,
            FOREIGN KEY (itinerary_id) REFERENCES itineraries(itinerary_id)
        )
    """)
    
    # Create indexes for performance
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_itineraries_session 
        ON itineraries(session_id)
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_itineraries_reel_url 
        ON itineraries(reel_url)
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_insights_itinerary 
        ON extracted_insights(itinerary_id)
    """)
    
    conn.commit()
    logger.info("Database initialized successfully")
