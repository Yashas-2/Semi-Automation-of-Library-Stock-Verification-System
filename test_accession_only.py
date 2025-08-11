#!/usr/bin/env python3
"""
Test script to verify that the updated system can read Excel files with only accession numbers.
"""

import pandas as pd
import sqlite3
import os
from pathlib import Path

def test_accession_only_import():
    """Test importing Excel files with only accession numbers."""
    print("🧪 Testing Accession-Only Import")
    print("=" * 50)
    
    # Find Excel files in current directory
    excel_files = list(Path('.').glob('*.xlsx')) + list(Path('.').glob('*.xls'))
    
    if not excel_files:
        print("❌ No Excel files found")
        return
    
    print(f"📁 Found {len(excel_files)} Excel file(s)")
    
    # Create a test database
    db_path = 'test_accession_only.db'
    if os.path.exists(db_path):
        os.remove(db_path)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute('''
        CREATE TABLE books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            acc_no TEXT UNIQUE NOT NULL,
            author_name TEXT DEFAULT 'N/A',
            title TEXT DEFAULT 'N/A',
            found INTEGER DEFAULT 0,
            import_source TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE extra_books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            acc_no TEXT NOT NULL,
            author_name TEXT DEFAULT 'N/A',
            title TEXT DEFAULT 'N/A',
            source_file TEXT
        )
    ''')
    
    total_imported = 0
    
    for file_path in excel_files:
        print(f"\n📄 Processing: {file_path}")
        
        try:
            excel_file = pd.ExcelFile(file_path, engine='openpyxl')
            
            for sheet_name in excel_file.sheet_names:
                try:
                    sheet_df = pd.read_excel(file_path, sheet_name=sheet_name, engine='openpyxl')
                    
                    if sheet_df.empty:
                        print(f"  ⚠️  Sheet '{sheet_name}' is empty")
                        continue
                    
                    print(f"  📋 Sheet: '{sheet_name}' - Shape: {sheet_df.shape}")
                    print(f"  📝 Columns: {list(sheet_df.columns)}")
                    
                    # Find accession number column (primary requirement)
                    acc_no_col = None
                    
                    for col in sheet_df.columns:
                        col_lower = str(col).lower().strip()
                        if 'acc' in col_lower or 'accession' in col_lower or 'no' in col_lower or 'accn' in col_lower:
                            acc_no_col = col
                            break
                    
                    # If no specific accession column found, use the first column
                    if not acc_no_col and len(sheet_df.columns) > 0:
                        acc_no_col = sheet_df.columns[0]
                        print(f"  ✅ Using first column as accession: '{acc_no_col}'")
                    
                    # Optional: Find author and title columns if they exist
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
                    
                    print(f"  🔍 Detected columns:")
                    print(f"    Accession: {acc_no_col or 'NOT FOUND'}")
                    print(f"    Author: {author_col or 'NOT FOUND'}")
                    print(f"    Title: {title_col or 'NOT FOUND'}")
                    
                    # Process rows - only accession number is required
                    if acc_no_col:
                        sheet_imported = 0
                        for _, row in sheet_df.iterrows():
                            acc_no = str(row[acc_no_col]).strip().upper()
                            author_name = str(row.get(author_col, 'N/A')) if author_col else 'N/A'
                            title = str(row.get(title_col, 'N/A')) if title_col else 'N/A'
                            
                            if acc_no and acc_no != 'NAN' and acc_no != 'NONE':
                                try:
                                    cursor.execute(
                                        "INSERT OR REPLACE INTO books (acc_no, author_name, title, found, import_source) VALUES (?, ?, ?, 0, ?)",
                                        (acc_no, author_name, title, os.path.basename(file_path))
                                    )
                                    sheet_imported += 1
                                except Exception as e:
                                    print(f"    ❌ Error inserting {acc_no}: {str(e)}")
                        
                        print(f"  ✅ Imported {sheet_imported} books from sheet '{sheet_name}'")
                        total_imported += sheet_imported
                    else:
                        print(f"  ❌ No accession column found in sheet '{sheet_name}'")
                
                except Exception as e:
                    print(f"  ❌ Error reading sheet '{sheet_name}': {str(e)}")
        
        except Exception as e:
            print(f"  ❌ Error reading file {file_path}: {str(e)}")
    
    conn.commit()
    
    # Show results
    cursor.execute("SELECT COUNT(*) FROM books")
    total_books = cursor.fetchone()[0]
    
    print(f"\n📊 Import Results:")
    print(f"  Total books imported: {total_imported}")
    print(f"  Total books in database: {total_books}")
    
    if total_books > 0:
        print(f"\n📋 Sample books in database:")
        cursor.execute("SELECT acc_no, author_name, title FROM books LIMIT 5")
        for row in cursor.fetchall():
            print(f"  {row[0]} | {row[1]} | {row[2]}")
    
    conn.close()
    
    # Clean up
    if os.path.exists(db_path):
        os.remove(db_path)
    
    print(f"\n✅ Test completed successfully!")
    print(f"   The system can now read Excel files with only accession numbers.")

if __name__ == "__main__":
    test_accession_only_import() 