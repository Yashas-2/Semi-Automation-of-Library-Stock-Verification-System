import pandas as pd
import os
import sys

def debug_excel_file(file_path):
    """Debug an Excel file to understand its structure"""
    
    print(f"🔍 Debugging Excel file: {file_path}")
    print("=" * 50)
    
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        return
    
    try:
        # Try to read the Excel file
        excel_file = pd.ExcelFile(file_path, engine='openpyxl')
        print(f"✅ Excel file opened successfully")
        print(f"📄 Sheets found: {excel_file.sheet_names}")
        
        for sheet_name in excel_file.sheet_names:
            print(f"\n📋 Processing sheet: '{sheet_name}'")
            
            try:
                sheet_df = pd.read_excel(file_path, sheet_name=sheet_name, engine='openpyxl')
                print(f"   📊 Sheet type: {type(sheet_df)}")
                print(f"   📋 Columns: {list(sheet_df.columns)}")
                print(f"   📏 Shape: {sheet_df.shape}")
                
                if not sheet_df.empty:
                    print(f"   📝 First few rows:")
                    print(sheet_df.head())
                    
                    # Check for accession number column
                    accn_no_col = None
                    for col in sheet_df.columns:
                        col_lower = str(col).lower().strip()
                        if 'acc' in col_lower or 'accession' in col_lower or 'no' in col_lower or 'accn' in col_lower:
                            accn_no_col = col
                            break
                    
                    if not accn_no_col and len(sheet_df.columns) > 0:
                        accn_no_col = sheet_df.columns[0]
                        print(f"   ⚠️  No specific accession column found, using first column: '{accn_no_col}'")
                    else:
                        print(f"   ✅ Accession column found: '{accn_no_col}'")
                    
                    # Check for author and title columns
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
                    
                    print(f"   👤 Author column: '{author_col}'")
                    print(f"   📚 Title column: '{title_col}'")
                    
                    # Test data extraction
                    if accn_no_col:
                        valid_rows = 0
                        total_rows = 0
                        
                        for idx, row in sheet_df.iterrows():
                            total_rows += 1
                            accn_no = str(row[accn_no_col]).strip().upper()
                            author_name = str(row.get(author_col, 'N/A')) if author_col else 'N/A'
                            title = str(row.get(title_col, 'N/A')) if title_col else 'N/A'
                            
                            if accn_no and accn_no != 'NAN' and accn_no != 'NONE':
                                valid_rows += 1
                                if total_rows <= 3:  # Show first 3 rows
                                    print(f"   ✅ Row {idx+1}: {accn_no} | {author_name} | {title}")
                            else:
                                if total_rows <= 3:  # Show first 3 invalid rows
                                    print(f"   ❌ Row {idx+1}: Invalid accession '{accn_no}'")
                        
                        print(f"   📈 Valid rows: {valid_rows}/{total_rows}")
                        
                        if valid_rows == 0:
                            print("   ⚠️  No valid rows found! Check your data format.")
                        elif valid_rows < total_rows:
                            print("   ⚠️  Some rows have invalid accession numbers.")
                        else:
                            print("   ✅ All rows have valid accession numbers!")
                
                else:
                    print("   ⚠️  Sheet is empty!")
                    
            except Exception as e:
                print(f"   ❌ Error processing sheet '{sheet_name}': {e}")
                
    except Exception as e:
        print(f"❌ Error opening Excel file: {e}")
        print("💡 Make sure the file is a valid Excel file (.xlsx or .xls)")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        debug_excel_file(file_path)
    else:
        print("Usage: python excel_debug.py <excel_file_path>")
        print("Example: python excel_debug.py my_books.xlsx") 