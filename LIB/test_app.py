import sqlite3
import pandas as pd

def test_database_creation():
    """Test if databases are created properly"""
    try:
        # Test Database A
        conn_a = sqlite3.connect('database_a.db')
        cursor_a = conn_a.cursor()
        cursor_a.execute('''
            CREATE TABLE IF NOT EXISTS books (
                acc_no TEXT PRIMARY KEY,
                author_name TEXT,
                title TEXT,
                found INTEGER DEFAULT 0
            )
        ''')
        conn_a.commit()
        
        # Test Database B
        conn_b = sqlite3.connect('database_b.db')
        cursor_b = conn_b.cursor()
        cursor_b.execute('''
            CREATE TABLE IF NOT EXISTS reference_books (
                acc_no TEXT PRIMARY KEY
            )
        ''')
        conn_b.commit()
        
        # Insert test data
        cursor_a.execute("INSERT OR REPLACE INTO books (acc_no, author_name, title, found) VALUES (?, ?, ?, ?)", 
                        ("TEST001", "Test Author", "Test Book", 0))
        cursor_b.execute("INSERT OR REPLACE INTO reference_books (acc_no) VALUES (?)", ("TEST001",))
        
        conn_a.commit()
        conn_b.commit()
        
        # Verify data
        cursor_a.execute("SELECT * FROM books")
        books = cursor_a.fetchall()
        print(f"Database A - Books: {books}")
        
        cursor_b.execute("SELECT * FROM reference_books")
        ref_books = cursor_b.fetchall()
        print(f"Database B - Reference Books: {ref_books}")
        
        conn_a.close()
        conn_b.close()
        
        print("Database test successful!")
        return True
        
    except Exception as e:
        print(f"Database test failed: {e}")
        return False

if __name__ == "__main__":
    test_database_creation() 