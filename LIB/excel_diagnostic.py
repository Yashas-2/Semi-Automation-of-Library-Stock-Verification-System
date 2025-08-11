#!/usr/bin/env python3
"""
Excel File Diagnostic Tool
Helps identify why Excel files aren't being read properly in the library system.
"""

import pandas as pd
import os
import sys
from pathlib import Path

def diagnose_excel_file(file_path):
    """Diagnose an Excel file to identify potential issues."""
    print(f"\n🔍 Diagnosing: {file_path}")
    print("=" * 60)
    
    if not os.path.exists(file_path):
        print(f"❌ File does not exist: {file_path}")
        return False
    
    try:
        # Try to read the Excel file
        excel_file = pd.ExcelFile(file_path, engine='openpyxl')
        print(f"✅ Excel file opened successfully")
        print(f"📊 Sheets found: {excel_file.sheet_names}")
        
        for sheet_name in excel_file.sheet_names:
            print(f"\n📋 Sheet: '{sheet_name}'")
            print("-" * 40)
            
            try:
                sheet_df = pd.read_excel(file_path, sheet_name=sheet_name, engine='openpyxl')
                
                print(f"📏 DataFrame shape: {sheet_df.shape}")
                print(f"📝 Column names: {list(sheet_df.columns)}")
                
                # Check for empty dataframe
                if sheet_df.empty:
                    print("⚠️  WARNING: Sheet is empty!")
                    continue
                
                # Check for required columns
                acc_no_col = None
                author_col = None
                title_col = None
                
                print("\n🔍 Column detection:")
                for col in sheet_df.columns:
                    col_lower = str(col).lower().strip()
                    print(f"  Column: '{col}' -> Lowercase: '{col_lower}'")
                    
                    if 'acc' in col_lower or 'accession' in col_lower or 'no' in col_lower or 'accn' in col_lower:
                        acc_no_col = col
                        print(f"    ✅ Matches accession number pattern")
                    
                    if 'author' in col_lower or 'name' in col_lower:
                        author_col = col
                        print(f"    ✅ Matches author pattern")
                    
                    if 'title' in col_lower or 'book' in col_lower:
                        title_col = col
                        print(f"    ✅ Matches title pattern")
                
                print(f"\n📋 Detected columns:")
                print(f"  Accession Number: {acc_no_col or 'NOT FOUND'}")
                print(f"  Author: {author_col or 'NOT FOUND'}")
                print(f"  Title: {title_col or 'NOT FOUND'}")
                
                if not acc_no_col:
                    print("❌ ERROR: No accession number column found!")
                    print("   Expected patterns: 'acc', 'accession', 'no', 'accn'")
                    continue
                
                # Show first few rows
                print(f"\n📄 First 3 rows of data:")
                print(sheet_df.head(3).to_string())
                
                # Count non-empty rows
                non_empty_rows = sheet_df.dropna().shape[0]
                print(f"\n📊 Data summary:")
                print(f"  Total rows: {len(sheet_df)}")
                print(f"  Non-empty rows: {non_empty_rows}")
                print(f"  Empty rows: {len(sheet_df) - non_empty_rows}")
                
                if non_empty_rows == 0:
                    print("⚠️  WARNING: No data rows found!")
                
            except Exception as e:
                print(f"❌ Error reading sheet '{sheet_name}': {str(e)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error opening Excel file: {str(e)}")
        return False

def main():
    print("🔧 Excel File Diagnostic Tool")
    print("=" * 60)
    
    # Check for files in current directory
    excel_files = list(Path('.').glob('*.xlsx')) + list(Path('.').glob('*.xls'))
    
    if not excel_files:
        print("❌ No Excel files found in current directory")
        print("   Please place your Excel files in this directory and run again")
        return
    
    print(f"📁 Found {len(excel_files)} Excel file(s):")
    for file in excel_files:
        print(f"   - {file}")
    
    print(f"\n🎯 Starting diagnosis...")
    
    success_count = 0
    for file_path in excel_files:
        if diagnose_excel_file(str(file_path)):
            success_count += 1
    
    print(f"\n📊 Diagnosis Summary:")
    print(f"   Files processed: {len(excel_files)}")
    print(f"   Files opened successfully: {success_count}")
    
    if success_count == 0:
        print("\n❌ No files could be processed!")
        print("   Common issues:")
        print("   - Files may be corrupted")
        print("   - Files may be password protected")
        print("   - Files may not be valid Excel format")
    else:
        print("\n✅ Some files were processed successfully")
        print("   Check the output above for column detection issues")

if __name__ == "__main__":
    main() 