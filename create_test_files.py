import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill

def create_test_excel_files():
    """Create test Excel files for Database A and Database B"""
    
    # Create test data for Database A (6 sheets)
    db_a_data = []
    for i in range(1, 7):  # 6 sheets
        sheet_data = []
        for j in range(1, 11):  # 10 books per sheet
            acc_no = f"ACC{i:02d}{j:03d}"
            author = f"Author {i}-{j}"
            title = f"Book Title {i}-{j}"
            sheet_data.append({
                'acc_no': acc_no,
                'author_name': author,
                'title': title
            })
        db_a_data.append(pd.DataFrame(sheet_data))
    
    # Create test data for Database B (60 sheets)
    db_b_data = []
    for i in range(1, 61):  # 60 sheets
        sheet_data = []
        for j in range(1, 6):  # 5 books per sheet
            acc_no = f"ACC{i:02d}{j:03d}"
            sheet_data.append({
                'acc_no': acc_no
            })
        db_b_data.append(pd.DataFrame(sheet_data))
    
    # Save Database A file
    with pd.ExcelWriter('test_database_a.xlsx', engine='openpyxl') as writer:
        for i, df in enumerate(db_a_data):
            df.to_excel(writer, sheet_name=f'Sheet{i+1}', index=False)
    
    # Save Database B file
    with pd.ExcelWriter('test_database_b.xlsx', engine='openpyxl') as writer:
        for i, df in enumerate(db_b_data):
            df.to_excel(writer, sheet_name=f'Sheet{i+1}', index=False)
    
    print("Test Excel files created:")
    print("- test_database_a.xlsx (6 sheets with acc_no, author_name, title)")
    print("- test_database_b.xlsx (60 sheets with acc_no only)")
    print("\nYou can now use these files to test the application!")

if __name__ == "__main__":
    create_test_excel_files() 