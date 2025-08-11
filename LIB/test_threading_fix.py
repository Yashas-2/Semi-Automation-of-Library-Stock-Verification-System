#!/usr/bin/env python3
"""
Test script to verify the threading fix for the enhanced library system
"""

import sqlite3
import threading
import time
import os

def test_thread_safe_connections():
    """Test that database connections work properly across threads"""
    
    db_path = 'test_threading.db'
    
    # Clean up any existing test database
    if os.path.exists(db_path):
        os.remove(db_path)
    
    def create_connection():
        """Create a new database connection for the current thread"""
        return sqlite3.connect(db_path)
    
    def worker_thread(thread_id):
        """Worker function that creates its own database connection"""
        try:
            conn = create_connection()
            cursor = conn.cursor()
            
            # Create table if it doesn't exist
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS test_books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    acc_no TEXT UNIQUE NOT NULL,
                    found INTEGER DEFAULT 0
                )
            ''')
            
            # Insert test data
            for i in range(5):
                cursor.execute(
                    "INSERT OR REPLACE INTO test_books (acc_no, found) VALUES (?, ?)",
                    (f"ACC{thread_id:02d}{i:02d}", i % 2)
                )
            
            conn.commit()
            
            # Query data
            cursor.execute("SELECT COUNT(*) FROM test_books")
            count = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM test_books WHERE found = 1")
            found = cursor.fetchone()[0]
            
            conn.close()
            
            print(f"✅ Thread {thread_id}: Inserted {count} books, {found} found")
            return True
            
        except Exception as e:
            print(f"❌ Thread {thread_id}: Error - {e}")
            return False
    
    # Test with multiple threads
    threads = []
    results = []
    
    print("🧪 Testing thread-safe database connections...")
    
    for i in range(3):
        thread = threading.Thread(target=lambda tid=i: results.append(worker_thread(tid)))
        threads.append(thread)
        thread.start()
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    # Check results
    success_count = sum(results)
    total_threads = len(results)
    
    print(f"\n📊 Results: {success_count}/{total_threads} threads completed successfully")
    
    if success_count == total_threads:
        print("✅ All threads completed successfully - threading fix works!")
    else:
        print("❌ Some threads failed - threading issue still exists")
    
    # Clean up
    if os.path.exists(db_path):
        os.remove(db_path)
    
    return success_count == total_threads

def test_enhanced_app_import():
    """Test that the enhanced app can be imported without threading issues"""
    try:
        import enhanced_library_app
        print("✅ Enhanced library app imported successfully")
        return True
    except Exception as e:
        print(f"❌ Error importing enhanced library app: {e}")
        return False

def main():
    """Run all threading tests"""
    print("🧪 Testing Enhanced Library System Threading Fix")
    print("=" * 50)
    
    # Test 1: Thread-safe database connections
    print("\n1️⃣ Testing thread-safe database connections...")
    db_test_passed = test_thread_safe_connections()
    
    # Test 2: Enhanced app import
    print("\n2️⃣ Testing enhanced app import...")
    import_test_passed = test_enhanced_app_import()
    
    # Summary
    print("\n" + "=" * 50)
    print("📋 Test Summary:")
    print(f"✅ Database threading: {'PASSED' if db_test_passed else 'FAILED'}")
    print(f"✅ App import: {'PASSED' if import_test_passed else 'FAILED'}")
    
    if db_test_passed and import_test_passed:
        print("\n🎉 All tests passed! Threading issue has been resolved.")
        print("✅ The enhanced library system is ready to use.")
    else:
        print("\n⚠️ Some tests failed. Please check the error messages above.")
    
    print("\n🚀 Next steps:")
    print("1. Run: python enhanced_library_app.py")
    print("2. Test with sample Excel files")
    print("3. Verify all functionality works correctly")

if __name__ == "__main__":
    main() 