import json
import sqlite3
from datetime import datetime
from typing import Dict, Any

class MemoryManager:
    def __init__(self, db_path: str = "memory.db"):
        self.db_path = db_path
        self._init_database()
    
    def _init_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # User preferences table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_preferences (
                user_id TEXT PRIMARY KEY,
                preferences TEXT,
                created_at TIMESTAMP,
                updated_at TIMESTAMP
            )
        ''')
        
        # Research history table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS research_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                topic TEXT,
                report TEXT,
                created_at TIMESTAMP
            )
        ''')
        
        # Conversation history table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS conversation_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                message TEXT,
                response TEXT,
                timestamp TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def store_user_preference(self, user_id: str, preferences: Dict[str, Any]):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO user_preferences 
            (user_id, preferences, created_at, updated_at)
            VALUES (?, ?, ?, ?)
        ''', (
            user_id, 
            json.dumps(preferences), 
            datetime.now(), 
            datetime.now()
        ))
        
        conn.commit()
        conn.close()
    
    def store_research_result(self, user_id: str, topic: str, report: Dict[str, Any]):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO research_history 
            (user_id, topic, report, created_at)
            VALUES (?, ?, ?, ?)
        ''', (user_id, topic, json.dumps(report), datetime.now()))
        
        conn.commit()
        conn.close()
    
    def get_user_context(self, user_id: str) -> Dict[str, Any]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get preferences
        cursor.execute('SELECT preferences FROM user_preferences WHERE user_id = ?', (user_id,))
        pref_result = cursor.fetchone()
        preferences = json.loads(pref_result[0]) if pref_result else {}
        
        # Get recent research
        cursor.execute('''
            SELECT topic, report, created_at 
            FROM research_history 
            WHERE user_id = ? 
            ORDER BY created_at DESC 
            LIMIT 5
        ''', (user_id,))
        research_results = cursor.fetchall()
        
        conn.close()
        
        return {
            "preferences": preferences,
            "recent_research": [
                {"topic": row[0], "created_at": row[2]} 
                for row in research_results
            ]
        }