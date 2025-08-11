import sqlite3
import os

def fix_database_schema():
    """Fix the database schema to use the correct column names"""
    
    db_path = 'library_stock.db'
    
    print("🔧 Fixing Database Schema")
    print("=" * 50)
    
    if not os.path.exists(db_path):
        print(f"❌ Database file not found: {db_path}")
        print("💡 Run the main application first to create the database")
        return
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check current schema
        print("📋 Checking current books table schema...")
        cursor.execute("PRAGMA table_info(books)")
        columns = cursor.fetchall()
        
        print("Current columns:")
        for col in columns:
            print(f"  {col[1]} ({col[2]})")
        
        # Check if we need to fix the schema
        column_names = [col[1] for col in columns]
        needs_fix = False
        
        if '"Accn No"' not in column_names:
            print("❌ Missing 'Accn No' column")
            needs_fix = True
        
        if 'Authors' not in column_names:
            print("❌ Missing 'Authors' column")
            needs_fix = True
        
        if 'Title' not in column_names:
            print("❌ Missing 'Title' column")
            needs_fix = True
        
        if needs_fix:
            print("\n🔄 Fixing database schema...")
            
            # Backup existing data if any
            cursor.execute("SELECT COUNT(*) FROM books")
            existing_count = cursor.fetchone()[0]
            
            if existing_count > 0:
                print(f"⚠️  Found {existing_count} existing records")
                backup_data = []
                cursor.execute("SELECT * FROM books")
                backup_data = cursor.fetchall()
                print("📦 Backing up existing data...")
            
            # Drop and recreate the table
            cursor.execute("DROP TABLE IF EXISTS books")
            
            # Create the correct table
            cursor.execute('''
                CREATE TABLE books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    "Accn No" TEXT UNIQUE NOT NULL,
                    Authors TEXT,
                    Title TEXT,
                    found INTEGER DEFAULT 0,
                    import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    import_source TEXT,
                    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Restore data if we had any
            if existing_count > 0 and backup_data:
                print("🔄 Restoring data with new schema...")
                # Note: This is a simplified restore - you might need to adjust column mapping
                for row in backup_data:
                    try:
                        # Assuming the old schema had accn_no, author_name, title
                        if len(row) >= 4:  # id, accn_no, author_name, title, found, etc.
                            cursor.execute(
                                'INSERT OR REPLACE INTO books ("Accn No", Authors, Title, found, import_source) VALUES (?, ?, ?, ?, ?)',
                                (row[1], row[2], row[3], row[4], row[6] if len(row) > 6 else 'Unknown')
                            )
                    except Exception as e:
                        print(f"⚠️  Could not restore row: {e}")
            
            conn.commit()
            print("✅ Books table schema fixed")
            
            # Verify the new schema
            cursor.execute("PRAGMA table_info(books)")
            columns = cursor.fetchall()
            print("\n📋 New books table schema:")
            for col in columns:
                print(f"  {col[1]} ({col[2]})")
            
            # Check data count
            cursor.execute("SELECT COUNT(*) FROM books")
            total_books = cursor.fetchone()[0]
            print(f"\n📚 Total books in database: {total_books}")
            
        else:
            print("✅ Books table schema is already correct")
        
        # Check extra_books table
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='extra_books'")
        if cursor.fetchone():
            print("\n📋 Checking extra_books table schema...")
            cursor.execute("PRAGMA table_info(extra_books)")
            columns = cursor.fetchall()
            
            column_names = [col[1] for col in columns]
            needs_fix = False
            
            if '"Accn No"' not in column_names:
                print("❌ Missing 'Accn No' column in extra_books")
                needs_fix = True
            
            if needs_fix:
                print("🔄 Fixing extra_books table schema...")
                cursor.execute("DROP TABLE IF EXISTS extra_books")
                
                cursor.execute('''
                    CREATE TABLE extra_books (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        "Accn No" TEXT,
                        Authors TEXT,
                        Title TEXT,
                        import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        source_file TEXT
                    )
                ''')
                
                conn.commit()
                print("✅ Extra_books table schema fixed")
            else:
                print("✅ Extra_books table schema is correct")
        
        # Check import_history table
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='import_history'")
        if not cursor.fetchone():
            print("\n🔄 Creating import_history table...")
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
        print("\n✅ Database schema fix completed!")
        
    except Exception as e:
        print(f"❌ Error fixing database schema: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    fix_database_schema() 