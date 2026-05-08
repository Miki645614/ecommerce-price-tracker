# database_manager.py

import sqlite3
import config

def get_db_connection():
    """Establishes a connection to the SQLite database."""
    conn = sqlite3.connect(config.DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database and creates the 'prices' table if it doesn't exist."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # The schema for our price tracking table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            url TEXT NOT NULL,
            product_name TEXT NOT NULL,
            price REAL NOT NULL,
            is_available INTEGER NOT NULL -- SQLite uses 1 for True, 0 for False
        );
    ''')
    
    conn.commit()
    conn.close()
    print("Database initialized.")

def insert_data(data_dict):
    """Inserts a dictionary of scraped data into the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO prices (timestamp, url, product_name, price, is_available)
        VALUES (?, ?, ?, ?, ?)
    ''', (
        data_dict['timestamp'],
        data_dict['url'],
        data_dict['product_name'],
        data_dict['price'],
        1 if data_dict['is_available'] else 0
    ))
    
    conn.commit()
    conn.close()