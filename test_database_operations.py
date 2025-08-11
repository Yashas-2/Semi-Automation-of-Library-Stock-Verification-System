import sqlite3
import pandas as pd
import os

def test_database_operations():
    """Test SQLite database operations"""
    
    # Create test database
    db_path = 'test_library.db'
    
    # Remove existing test database
    if os.path.exists(db_path):
        os.remove(db_path)
    
    print("🔧 Testing SQLite Database Operations")
    print("=" * 50)
    
    try:
        # Create connection
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Create tables
        print("📋 Creating tables...")
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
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
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS extra_books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                accn_no TEXT,
                author_name TEXT,
                title TEXT,
                import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                source_file TEXT
            )
        ''')
        
        conn.commit()
        print("✅ Tables created successfully")
        
        # Create test Excel file
        print("\n📄 Creating test Excel file...")
        test_data = {
            'Accn No': ['ACC001', 'ACC002', 'ACC003'],
            'Author': ['Author 1', 'Author 2', 'Author 3'],
            'Title': ['Book 1', 'Book 2', 'Book 3']
        }
        
        df = pd.DataFrame(test_data)
        test_file = 'test_books.xlsx'
        df.to_excel(test_file, index=False)
        print(f"✅ Test Excel file created: {test_file}")
        print(f"Data:\n{df}")
        
        # Test reading Excel and inserting into database
        print("\n🔄 Testing Excel reading and database insertion...")
        
        excel_file = pd.ExcelFile(test_file, engine='openpyxl')
        
        for sheet_name in excel_file.sheet_names:
            print(f"\n📋 Processing sheet: {sheet_name}")
            
            sheet_df = pd.read_excel(test_file, sheet_name=sheet_name, engine='openpyxl')
            print(f"Columns: {list(sheet_df.columns)}")
            
            # Find accession number column
            accn_no_col = None
            for col in sheet_df.columns:
                col_lower = str(col).lower().strip()
                if 'acc' in col_lower or 'accession' in col_lower or 'no' in col_lower or 'accn' in col_lower:
                    accn_no_col = col
                    break
            
            if not accn_no_col and len(sheet_df.columns) > 0:
                accn_no_col = sheet_df.columns[0]
            
            print(f"Accession column: {accn_no_col}")
            
            # Find author and title columns
            author_col = None
            title_col = None
            
            for col in sheet_df.columns:
                col_lower = str(col).lower().strip()
                if 'author' in col_lower or 'name' in col_lower:
                    author_col = col
                    break
            
            for col in sheet_df.columns:
                col_lower = str(col).lower().strip()
                if 'title' in col_lower or 'book' in col_lower:
                    title_col = col
                    break
            
            print(f"Author column: {author_col}")
            print(f"Title column: {title_col}")
            
            # Process rows and insert into database
            if accn_no_col:
                inserted_count = 0
                for _, row in sheet_df.iterrows():
                    accn_no = str(row[accn_no_col]).strip().upper()
                    author_name = str(row.get(author_col, 'N/A')) if author_col else 'N/A'
                    title = str(row.get(title_col, 'N/A')) if title_col else 'N/A'
                    
                    print(f"Processing: {accn_no} | {author_name} | {title}")
                    
                    if accn_no and accn_no != 'NAN' and accn_no != 'NONE':
                        try:
                            cursor.execute(
                                "INSERT OR REPLACE INTO books (accn_no, author_name, title, found, import_source) VALUES (?, ?, ?, 0, ?)",
                                (accn_no, author_name, title, os.path.basename(test_file))
                            )
                            inserted_count += 1
                            print(f"✅ Inserted: {accn_no}")
                        except Exception as e:
                            print(f"❌ Error inserting {accn_no}: {e}")
                    else:
                        print(f"❌ Invalid accession: {accn_no}")
                
                conn.commit()
                print(f"\n📊 Inserted {inserted_count} records")
        
        # Verify data in database
        print("\n🔍 Verifying database contents...")
        cursor.execute("SELECT COUNT(*) FROM books")
        total_books = cursor.fetchone()[0]
        print(f"Total books in database: {total_books}")
        
        cursor.execute("SELECT accn_no, author_name, title FROM books")
        books = cursor.fetchall()
        
        print("\n📚 Books in database:")
        for book in books:
            print(f"  {book[0]} | {book[1]} | {book[2]}")
        
        conn.close()
        
        # Clean up
        if os.path.exists(test_file):
            os.remove(test_file)
            print(f"\n🧹 Cleaned up test file: {test_file}")
        
        if os.path.exists(db_path):
            os.remove(db_path)
            print(f"🧹 Cleaned up test database: {db_path}")
        
        print("\n✅ Database operations test completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during database operations: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_database_operations() 