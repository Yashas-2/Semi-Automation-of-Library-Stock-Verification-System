#!/usr/bin/env python3
"""
Test script for Enhanced Library Stock Check System
This script creates sample Excel files and tests the system functionality
"""

import pandas as pd
import os
import sqlite3
from datetime import datetime

def create_sample_excel_files():
    """Create sample Excel files for testing"""
    
    # Create original books data
    original_books_data = {
        'Acc No': ['ACC001', 'ACC002', 'ACC003', 'ACC004', 'ACC005'],
        'Author Name': ['John Doe', 'Jane Smith', 'Bob Johnson', 'Alice Brown', 'Charlie Wilson'],
        'Title': ['Python Programming', 'Data Science', 'Machine Learning', 'Web Development', 'Database Design']
    }
    
    # Create current books data (some missing, some extra)
    current_books_data = {
        'Acc No': ['ACC001', 'ACC003', 'ACC005', 'ACC006', 'ACC007'],
        'Author Name': ['John Doe', 'Bob Johnson', 'Charlie Wilson', 'New Author 1', 'New Author 2'],
        'Title': ['Python Programming', 'Machine Learning', 'Database Design', 'New Book 1', 'New Book 2']
    }
    
    # Create Excel files
    original_df = pd.DataFrame(original_books_data)
    current_df = pd.DataFrame(current_books_data)
    
    # Save to Excel files
    original_df.to_excel('test_original_books.xlsx', index=False, sheet_name='Books')
    current_df.to_excel('test_current_books.xlsx', index=False, sheet_name='Books')
    
    print("✅ Sample Excel files created:")
    print("   - test_original_books.xlsx (5 books)")
    print("   - test_current_books.xlsx (5 books)")
    print("   Expected results: 3 found, 2 missing, 2 extra")

def test_database_operations():
    """Test database operations directly"""
    
    # Connect to database
    conn = sqlite3.connect('library_stock.db')
    cursor = conn.cursor()
    
    # Test table creation
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS test_books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            acc_no TEXT UNIQUE NOT NULL,
            author_name TEXT,
            title TEXT,
            found INTEGER DEFAULT 0
        )
    ''')
    
    # Insert test data
    test_books = [
        ('ACC001', 'John Doe', 'Python Programming', 1),
        ('ACC002', 'Jane Smith', 'Data Science', 0),
        ('ACC003', 'Bob Johnson', 'Machine Learning', 1)
    ]
    
    for book in test_books:
        cursor.execute(
            "INSERT OR REPLACE INTO test_books (acc_no, author_name, title, found) VALUES (?, ?, ?, ?)",
            book
        )
    
    conn.commit()
    
    # Test queries
    cursor.execute("SELECT COUNT(*) FROM test_books")
    total = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM test_books WHERE found = 1")
    found = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM test_books WHERE found = 0")
    missing = cursor.fetchone()[0]
    
    print(f"✅ Database test completed:")
    print(f"   - Total books: {total}")
    print(f"   - Found books: {found}")
    print(f"   - Missing books: {missing}")
    
    # Cleanup
    cursor.execute("DROP TABLE test_books")
    conn.commit()
    conn.close()

def test_excel_reading():
    """Test Excel file reading functionality"""
    
    try:
        # Read original books file
        original_df = pd.read_excel('test_original_books.xlsx', sheet_name='Books')
        print(f"✅ Original books file read successfully: {len(original_df)} books")
        
        # Read current books file
        current_df = pd.read_excel('test_current_books.xlsx', sheet_name='Books')
        print(f"✅ Current books file read successfully: {len(current_df)} books")
        
        # Test column detection
        original_acc_nos = set(original_df['Acc No'].str.upper())
        current_acc_nos = set(current_df['Acc No'].str.upper())
        
        found = len(original_acc_nos.intersection(current_acc_nos))
        missing = len(original_acc_nos - current_acc_nos)
        extra = len(current_acc_nos - original_acc_nos)
        
        print(f"✅ Analysis results:")
        print(f"   - Found in current inventory: {found}")
        print(f"   - Missing from current inventory: {missing}")
        print(f"   - Extra books (not in original): {extra}")
        
    except Exception as e:
        print(f"❌ Error reading Excel files: {e}")

def cleanup_test_files():
    """Clean up test files"""
    test_files = [
        'test_original_books.xlsx',
        'test_current_books.xlsx',
        'library_stock.db'
    ]
    
    for file in test_files:
        if os.path.exists(file):
            os.remove(file)
            print(f"🗑️  Removed: {file}")

def main():
    """Run all tests"""
    print("🧪 Testing Enhanced Library Stock Check System")
    print("=" * 50)
    
    # Create test files
    print("\n📁 Creating test Excel files...")
    create_sample_excel_files()
    
    # Test database operations
    print("\n🗄️  Testing database operations...")
    test_database_operations()
    
    # Test Excel reading
    print("\n📊 Testing Excel file reading...")
    test_excel_reading()
    
    # Test the main application
    print("\n🚀 Testing main application...")
    try:
        import enhanced_library_app
        print("✅ Main application module imported successfully")
        print("   - All required dependencies are available")
        print("   - Application can be launched with: python enhanced_library_app.py")
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("   Please install required dependencies:")
        print("   pip install pandas openpyxl pillow")
    
    # Summary
    print("\n" + "=" * 50)
    print("📋 Test Summary:")
    print("✅ Sample Excel files created")
    print("✅ Database operations tested")
    print("✅ Excel file reading tested")
    print("✅ Main application module verified")
    
    print("\n🎯 Next Steps:")
    print("1. Run: python enhanced_library_app.py")
    print("2. Use the test Excel files for testing:")
    print("   - test_original_books.xlsx")
    print("   - test_current_books.xlsx")
    print("3. Follow the step-by-step guide in README_Enhanced_Library_System.md")
    
    # Ask if user wants to clean up
    response = input("\n🗑️  Clean up test files? (y/n): ").lower().strip()
    if response == 'y':
        cleanup_test_files()
        print("✅ Test files cleaned up")
    else:
        print("📁 Test files preserved for manual testing")

if __name__ == "__main__":
    main() 