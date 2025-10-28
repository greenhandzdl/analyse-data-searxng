import sqlite3
import os
from typing import List, Tuple


def create_database(db_path: str) -> None:
    """
    Create the database and descriptions table if they don't exist
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create descriptions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS descriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            comment REAL DEFAULT NULL  -- For sentiment analysis result
        )
    ''')
    
    conn.commit()
    conn.close()


def insert_descriptions(db_path: str, descriptions: List[str]) -> None:
    """
    Insert descriptions into the database
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Insert each description
    for desc in descriptions:
        cursor.execute('INSERT INTO descriptions (description) VALUES (?)', (desc,))
    
    conn.commit()
    conn.close()


def update_sentiment(db_path: str, desc_id: int, sentiment: float) -> None:
    """
    Update the sentiment value for a specific description
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE descriptions 
        SET comment = ? 
        WHERE id = ?
    ''', (sentiment, desc_id))
    
    conn.commit()
    conn.close()


def get_descriptions_with_sentiment(db_path: str) -> List[Tuple[int, str, float]]:
    """
    Get all descriptions with their sentiment values
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, description, comment FROM descriptions')
    results = cursor.fetchall()
    
    conn.close()
    return results


def get_descriptions_by_sentiment_range(db_path: str, min_val: float, max_val: float) -> List[str]:
    """
    Get descriptions within a specific sentiment range
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT description 
        FROM descriptions 
        WHERE comment >= ? AND comment <= ?
    ''', (min_val, max_val))
    
    results = cursor.fetchall()
    
    conn.close()
    return [row[0] for row in results]