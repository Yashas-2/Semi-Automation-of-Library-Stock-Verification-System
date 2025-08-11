import sqlite3
import os

def check_and_fix_database_schema():
    """Check and fix the database schema"""
    
    db_path = 'library_stock.db'
    
    print("🔍 Checking Database Schema")
    print("=" * 50)
    
    if not os.path.exists(db_path):
        print(f"❌ Database file not found: {db_path}")
        return
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check if books table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='books'")
        if cursor.fetchone():
            print("✅ Books table exists")
            
            # Check table schema
            cursor.execute("PRAGMA table_info(books)")
            columns = cursor.fetchall()
            print("\n📋 Current books table schema:")
            for col in columns:
                print(f"  {col[1]} ({col[2]})")
            
            # Check if we need to recreate the table
            column_names = [col[1] for col in columns]
            needs_recreation = False
            
            if 'accn_no' not in column_names:
                print("❌ Missing 'accn_no' column")
                needs_recreation = True
            
            if 'author_name' not in column_names:
                print("❌ Missing 'author_name' column")
                needs_recreation = True
            
            if needs_recreation:
                print("\n🔄 Recreating books table with correct schema...")
                
                # Drop the old table
                cursor.execute("DROP TABLE IF EXISTS books")
                
                # Create the new table with correct schema
                cursor.execute('''
                    CREATE TABLE books (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        accn_no TEXT UNIQUE NOT NULL,
                        author_name TEXT,
                        title TEXT,
                        found INTEGER DEFAULT 0,
                        import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        import_source TEXT,
                        last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                ''')
                
                conn.commit()
                print("✅ Books table recreated with correct schema")
                
                # Verify the new schema
                cursor.execute("PRAGMA table_info(books)")
                columns = cursor.fetchall()
                print("\n📋 New books table schema:")
                for col in columns:
                    print(f"  {col[1]} ({col[2]})")
            else:
                print("✅ Books table schema is correct")
        
        else:
            print("❌ Books table does not exist")
            print("🔄 Creating books table...")
            
            cursor.execute('''
                CREATE TABLE books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    accn_no TEXT UNIQUE NOT NULL,
                    author_name TEXT,
                    title TEXT,
                    found INTEGER DEFAULT 0,
                    import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    import_source TEXT,
                    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            conn.commit()
            print("✅ Books table created")
        
        # Check extra_books table
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='extra_books'")
        if cursor.fetchone():
            print("✅ Extra_books table exists")
            
            # Check table schema
            cursor.execute("PRAGMA table_info(extra_books)")
            columns = cursor.fetchall()
            print("\n📋 Current extra_books table schema:")
            for col in columns:
                print(f"  {col[1]} ({col[2]})")
            
            # Check if we need to recreate the table
            column_names = [col[1] for col in columns]
            needs_recreation = False
            
            if 'accn_no' not in column_names:
                print("❌ Missing 'accn_no' column")
                needs_recreation = True
            
            if needs_recreation:
                print("\n🔄 Recreating extra_books table with correct schema...")
                
                # Drop the old table
                cursor.execute("DROP TABLE IF EXISTS extra_books")
                
                # Create the new table with correct schema
                cursor.execute('''
                    CREATE TABLE extra_books (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        accn_no TEXT,
                        author_name TEXT,
                        title TEXT,
                        import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        source_file TEXT
                    )
                ''')
                
                conn.commit()
                print("✅ Extra_books table recreated with correct schema")
        else:
            print("❌ Extra_books table does not exist")
            print("🔄 Creating extra_books table...")
            
            cursor.execute('''
                CREATE TABLE extra_books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    accn_no TEXT,
                    author_name TEXT,
                    title TEXT,
                    import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    source_file TEXT
                )
            ''')
            
            conn.commit()
            print("✅ Extra_books table created")
        
        # Check import_history table
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='import_history'")
        if not cursor.fetchone():
            print("🔄 Creating import_history table...")
            
            cursor.execute('''
                CREATE TABLE import_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    source_file TEXT,
                    total_books INTEGER,
                    found_books INTEGER,
                    missing_books INTEGER,
                    extra_books INTEGER,
                    status TEXT
                )
            ''')
            
            conn.commit()
            print("✅ Import_history table created")
        else:
            print("✅ Import_history table exists")
        
        conn.close()
        print("\n✅ Database schema check completed!")
        
    except Exception as e:
        print(f"❌ Error checking database schema: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    check_and_fix_database_schema() 