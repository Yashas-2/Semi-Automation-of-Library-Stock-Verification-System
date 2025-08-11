import pandas as pd
import sqlite3
import os
import sys

def diagnose_excel_issue():
    """Diagnose why Excel files are not being read properly"""
    
    print("🔍 Excel File Reading Diagnosis")
    print("=" * 50)
    
    # Check if library_stock.db exists
    db_path = 'library_stock.db'
    if os.path.exists(db_path):
        print(f"✅ Database file exists: {db_path}")
        
        # Check database schema
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Check books table schema
            cursor.execute("PRAGMA table_info(books)")
            columns = cursor.fetchall()
            print("\n📋 Books table schema:")
            for col in columns:
                print(f"  {col[1]} ({col[2]})")
            
            # Check if table has data
            cursor.execute("SELECT COUNT(*) FROM books")
            total_books = cursor.fetchone()[0]
            print(f"\n📚 Total books in database: {total_books}")
            
            if total_books > 0:
                cursor.execute('SELECT "Accn No", Authors, Title FROM books LIMIT 3')
                books = cursor.fetchall()
                print("\n📖 Sample books:")
                for book in books:
                    print(f"  {book[0]} | {book[1]} | {book[2]}")
            else:
                print("❌ No books found in database")
            
            conn.close()
            
        except Exception as e:
            print(f"❌ Error checking database: {e}")
    else:
        print(f"❌ Database file not found: {db_path}")
    
    # Ask user for Excel file path
    print("\n" + "=" * 50)
    print("📄 Excel File Analysis")
    print("=" * 50)
    
    if len(sys.argv) > 1:
        excel_file = sys.argv[1]
    else:
        excel_file = input("Enter the path to your Excel file: ").strip()
    
    # Remove quotes if present
    excel_file = excel_file.strip('"').strip("'")
    
    if not os.path.exists(excel_file):
        print(f"❌ File not found: {excel_file}")
        print("💡 Make sure the file path is correct and the file exists")
        return
    
    print(f"🔍 Analyzing Excel file: {excel_file}")
    
    try:
        # Try to read the Excel file
        excel_file_obj = pd.ExcelFile(excel_file, engine='openpyxl')
        print(f"✅ Excel file opened successfully")
        print(f"📄 Sheets found: {excel_file_obj.sheet_names}")
        
        for sheet_name in excel_file_obj.sheet_names:
            print(f"\n📋 Processing sheet: '{sheet_name}'")
            
            try:
                sheet_df = pd.read_excel(excel_file, sheet_name=sheet_name, engine='openpyxl')
                print(f"   📊 Sheet type: {type(sheet_df)}")
                print(f"   📋 Columns: {list(sheet_df.columns)}")
                print(f"   📏 Shape: {sheet_df.shape}")
                
                if not sheet_df.empty:
                    print(f"   📝 First few rows:")
                    print(sheet_df.head())
                    
                    # Check for required columns
                    accn_no_col = None
                    authors_col = None
                    title_col = None
                    
                    for col in sheet_df.columns:
                        col_lower = str(col).lower().strip()
                        if 'acc' in col_lower or 'accession' in col_lower or 'no' in col_lower or 'accn' in col_lower:
                            accn_no_col = col
                        elif 'author' in col_lower or 'authors' in col_lower:
                            authors_col = col
                        elif 'title' in col_lower:
                            title_col = col
                    
                    print(f"\n   🔍 Column Detection:")
                    print(f"     Accn No column: {accn_no_col or 'NOT FOUND'}")
                    print(f"     Authors column: {authors_col or 'NOT FOUND'}")
                    print(f"     Title column: {title_col or 'NOT FOUND'}")
                    
                    # Test data extraction
                    if accn_no_col:
                        valid_rows = 0
                        total_rows = 0
                        
                        print(f"\n   📊 Data Validation:")
                        for idx, row in sheet_df.iterrows():
                            total_rows += 1
                            accn_no = str(row[accn_no_col]).strip().upper()
                            authors = str(row.get(authors_col, 'N/A')) if authors_col else 'N/A'
                            title = str(row.get(title_col, 'N/A')) if title_col else 'N/A'
                            
                            if accn_no and accn_no != 'NAN' and accn_no != 'NONE':
                                valid_rows += 1
                                if total_rows <= 3:  # Show first 3 rows
                                    print(f"     ✅ Row {idx+1}: {accn_no} | {authors} | {title}")
                            else:
                                if total_rows <= 3:  # Show first 3 invalid rows
                                    print(f"     ❌ Row {idx+1}: Invalid accession '{accn_no}'")
                        
                        print(f"\n   📈 Summary: {valid_rows}/{total_rows} valid rows")
                        
                        if valid_rows == 0:
                            print("   ⚠️  No valid rows found! Check your data format.")
                        elif valid_rows < total_rows:
                            print("   ⚠️  Some rows have invalid accession numbers.")
                        else:
                            print("   ✅ All rows have valid accession numbers!")
                    
                    # Test database insertion
                    if accn_no_col and valid_rows > 0:
                        print(f"\n   🗄️  Testing database insertion...")
                        
                        # Create test database
                        test_db = 'test_insertion.db'
                        if os.path.exists(test_db):
                            os.remove(test_db)
                        
                        conn = sqlite3.connect(test_db)
                        cursor = conn.cursor()
                        
                        # Create table with correct schema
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
                        
                        # Try to insert data
                        inserted_count = 0
                        for idx, row in sheet_df.iterrows():
                            accn_no = str(row[accn_no_col]).strip().upper()
                            authors = str(row.get(authors_col, 'N/A')) if authors_col else 'N/A'
                            title = str(row.get(title_col, 'N/A')) if title_col else 'N/A'
                            
                            if accn_no and accn_no != 'NAN' and accn_no != 'NONE':
                                try:
                                    cursor.execute(
                                        'INSERT OR REPLACE INTO books ("Accn No", Authors, Title, found, import_source) VALUES (?, ?, ?, 0, ?)',
                                        (accn_no, authors, title, os.path.basename(excel_file))
                                    )
                                    inserted_count += 1
                                except Exception as e:
                                    print(f"     ❌ Error inserting {accn_no}: {e}")
                        
                        conn.commit()
                        print(f"     ✅ Successfully inserted {inserted_count} records")
                        
                        # Verify insertion
                        cursor.execute("SELECT COUNT(*) FROM books")
                        total_inserted = cursor.fetchone()[0]
                        print(f"     📊 Total records in test database: {total_inserted}")
                        
                        conn.close()
                        
                        # Clean up
                        if os.path.exists(test_db):
                            os.remove(test_db)
                
                else:
                    print("   ⚠️  Sheet is empty!")
                    
            except Exception as e:
                print(f"   ❌ Error processing sheet '{sheet_name}': {e}")
                
    except Exception as e:
        print(f"❌ Error opening Excel file: {e}")
        print("💡 Make sure the file is a valid Excel file (.xlsx or .xls)")

if __name__ == "__main__":
    diagnose_excel_issue() 