import sqlite3
import pandas as pd
import os
import threading
import time

def debug_database_building():
    """Debug the database building process"""
    
    print("🔧 Debugging Database Building Process")
    print("=" * 50)
    
    # Create test Excel file
    test_data = {
        'Accn No': ['ACC001', 'ACC002', 'ACC003'],
        'Author': ['Author 1', 'Author 2', 'Author 3'],
        'Title': ['Book 1', 'Book 2', 'Book 3']
    }
    
    df = pd.DataFrame(test_data)
    test_file = 'debug_test.xlsx'
    df.to_excel(test_file, index=False)
    
    print(f"✅ Created test file: {test_file}")
    print(f"Data:\n{df}")
    
    # Simulate the database building process
    try:
        # Create database connection
        db_path = 'library_stock.db'
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        print(f"\n📋 Creating tables in: {db_path}")
        
        # Create tables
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
        
        # Clear existing books
        cursor.execute("DELETE FROM books")
        conn.commit()
        print("✅ Cleared existing books")
        
        # Process the test file
        files = [test_file]
        total_files = len(files)
        current_file = 0
        
        for file_path in files:
            current_file += 1
            progress = int((current_file / total_files) * 100)
            print(f"\n📁 Processing file {current_file}/{total_files}: {file_path}")
            print(f"📊 Progress: {progress}%")
            
            try:
                excel_file = pd.ExcelFile(file_path, engine='openpyxl')
                print(f"✅ Excel file opened successfully")
                print(f"📄 Sheets: {excel_file.sheet_names}")
                
                for sheet_name in excel_file.sheet_names:
                    print(f"\n📋 Processing sheet: {sheet_name}")
                    
                    try:
                        sheet_df = pd.read_excel(file_path, sheet_name=sheet_name, engine='openpyxl')
                        print(f"📊 Sheet type: {type(sheet_df)}")
                        print(f"📋 Columns: {list(sheet_df.columns)}")
                        print(f"📏 Shape: {sheet_df.shape}")
                        
                        if isinstance(sheet_df, pd.Series):
                            sheet_df = sheet_df.to_frame()
                            if sheet_df.columns[0] == 0:
                                sheet_df.columns = ['Accn No']
                            else:
                                sheet_df.columns = [sheet_df.name if sheet_df.name else 'Accn No']
                            print(f"🔄 Converted Series to DataFrame")
                        elif not isinstance(sheet_df, pd.DataFrame):
                            print(f"❌ Skipping non-DataFrame sheet")
                            continue
                        
                        # Find accession number column
                        accn_no_col = None
                        for col in sheet_df.columns:
                            col_lower = str(col).lower().strip()
                            if 'acc' in col_lower or 'accession' in col_lower or 'no' in col_lower or 'accn' in col_lower:
                                accn_no_col = col
                                break
                        
                        if not accn_no_col and len(sheet_df.columns) > 0:
                            accn_no_col = sheet_df.columns[0]
                            print(f"⚠️  Using first column as accession: {accn_no_col}")
                        else:
                            print(f"✅ Found accession column: {accn_no_col}")
                        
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
                        
                        print(f"👤 Author column: {author_col}")
                        print(f"📚 Title column: {title_col}")
                        
                        # Process rows
                        if accn_no_col:
                            inserted_count = 0
                            for idx, row in sheet_df.iterrows():
                                accn_no = str(row[accn_no_col]).strip().upper()
                                author_name = str(row.get(author_col, 'N/A')) if author_col else 'N/A'
                                title = str(row.get(title_col, 'N/A')) if title_col else 'N/A'
                                
                                print(f"  📝 Row {idx+1}: {accn_no} | {author_name} | {title}")
                                
                                if accn_no and accn_no != 'NAN' and accn_no != 'NONE':
                                    try:
                                        cursor.execute(
                                            "INSERT OR REPLACE INTO books (accn_no, author_name, title, found, import_source) VALUES (?, ?, ?, 0, ?)",
                                            (accn_no, author_name, title, os.path.basename(file_path))
                                        )
                                        inserted_count += 1
                                        print(f"    ✅ Inserted: {accn_no}")
                                    except Exception as e:
                                        print(f"    ❌ Error inserting {accn_no}: {e}")
                                else:
                                    print(f"    ❌ Invalid accession: {accn_no}")
                            
                            conn.commit()
                            print(f"\n📊 Inserted {inserted_count} records from this sheet")
                        else:
                            print("❌ No accession column found")
                    
                    except Exception as sheet_error:
                        print(f"❌ Error processing sheet '{sheet_name}': {sheet_error}")
                        continue
                
            except Exception as e:
                print(f"❌ Error reading file {file_path}: {e}")
        
        # Verify results
        print("\n🔍 Verifying database contents...")
        cursor.execute("SELECT COUNT(*) FROM books")
        total_books = cursor.fetchone()[0]
        print(f"📚 Total books in database: {total_books}")
        
        if total_books > 0:
            cursor.execute("SELECT accn_no, author_name, title FROM books LIMIT 5")
            books = cursor.fetchall()
            print("\n📖 Sample books in database:")
            for book in books:
                print(f"  {book[0]} | {book[1]} | {book[2]}")
        else:
            print("❌ No books found in database!")
        
        conn.close()
        
        # Clean up
        if os.path.exists(test_file):
            try:
                os.remove(test_file)
                print(f"\n🧹 Cleaned up test file: {test_file}")
            except:
                pass
        
        print("\n✅ Debug process completed!")
        
    except Exception as e:
        print(f"❌ Error during debug process: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_database_building() 