import pandas as pd
import os

def test_excel_reading():
    """Test Excel file reading with column detection"""
    
    # Create a test Excel file
    test_data = {
        'Accn No': ['ACC001', 'ACC002', 'ACC003'],
        'Author': ['Author 1', 'Author 2', 'Author 3'],
        'Title': ['Book 1', 'Book 2', 'Book 3']
    }
    
    df = pd.DataFrame(test_data)
    test_file = 'test_excel.xlsx'
    df.to_excel(test_file, index=False)
    
    print(f"Created test file: {test_file}")
    print(f"Data:\n{df}")
    
    # Test reading the file
    try:
        excel_file = pd.ExcelFile(test_file, engine='openpyxl')
        
        for sheet_name in excel_file.sheet_names:
            print(f"\nProcessing sheet: {sheet_name}")
            
            sheet_df = pd.read_excel(test_file, sheet_name=sheet_name, engine='openpyxl')
            print(f"Sheet type: {type(sheet_df)}")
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
            
            # Process rows
            if accn_no_col:
                for _, row in sheet_df.iterrows():
                    accn_no = str(row[accn_no_col]).strip().upper()
                    author_name = str(row.get(author_col, 'N/A')) if author_col else 'N/A'
                    title = str(row.get(title_col, 'N/A')) if title_col else 'N/A'
                    
                    print(f"Row: {accn_no} | {author_name} | {title}")
                    
                    if accn_no and accn_no != 'NAN' and accn_no != 'NONE':
                        print(f"✅ Valid row: {accn_no}")
                    else:
                        print(f"❌ Invalid row: {accn_no}")
    
    except Exception as e:
        print(f"Error reading Excel file: {e}")
    
    finally:
        # Clean up
        if os.path.exists(test_file):
            os.remove(test_file)
            print(f"\nCleaned up test file: {test_file}")

if __name__ == "__main__":
    test_excel_reading() 