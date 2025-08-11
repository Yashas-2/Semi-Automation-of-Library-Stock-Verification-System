# Enhanced Library Stock Check System

## Overview

The Enhanced Library Stock Check System is a comprehensive Python application designed to manage library book inventories efficiently. It can handle multiple Excel files containing book data, track found/missing books, and generate detailed reports.

## Features

### 🎯 Core Features
- **Multi-file Import**: Import multiple Excel files with current books
- **Original Database Building**: Create a master database from original book Excel files
- **Automatic Tracking**: Automatically track found/missing books
- **Extra Books Detection**: Identify books that are not in the original database
- **Comprehensive Reporting**: Export detailed reports in Excel format
- **Import History**: Track all import operations with timestamps
- **Modern UI**: Tabbed interface with professional design

### 📊 Database Structure
- **Main Books Table**: Stores all original books with found status
- **Extra Books Table**: Tracks books not in original database
- **Import History Table**: Records all import operations

### 📈 Reporting Capabilities
- **Missing Books Report**: Export books not found in current inventory
- **Extra Books Report**: Export books not in original database
- **Complete Report**: Comprehensive report with all books and status
- **Statistics Dashboard**: Real-time statistics display

## Installation & Setup

### Prerequisites
```bash
pip install pandas openpyxl pillow tkinter sqlite3
```

### Files Required
- `enhanced_library_app.py` - Main application
- `mce_logo.png` - Application logo (optional)
- `mce_logo.ico` - Application icon (optional)

## Step-by-Step Usage Guide

### Step 1: Launch the Application
```bash
python enhanced_library_app.py
```

### Step 2: Build Original Database
1. **Navigate to "Database Management" tab**
2. **Add Original Files**: Click "Add Files" to select Excel files containing original book data
3. **Build Database**: Click "BUILD ORIGINAL DATABASE" to create the master database
4. **Verification**: Check the database information section for confirmation

### Step 3: Import Current Books
1. **Navigate to "Import Data" tab**
2. **Add Current Files**: Click "Add Files" to select Excel files with current book inventory
3. **Import Books**: Click "IMPORT CURRENT BOOKS" to process the files
4. **Review Results**: Check the import summary for found/missing/extra books

### Step 4: Generate Reports
1. **Navigate to "Reports & Export" tab**
2. **Export Missing Books**: Click "Export Missing Books" to get books not in current inventory
3. **Export Extra Books**: Click "Export Extra Books" to get books not in original database
4. **Export Complete Report**: Click "Export Complete Report" for comprehensive analysis

### Step 5: Monitor Statistics
- **Real-time Statistics**: View current counts in the statistics section
- **Import History**: Review all import operations in the history table
- **Database Information**: Check database status and book counts

## Excel File Format Requirements

### Original Books Files
The system expects Excel files with the following columns (column names are flexible):
- **Accession Number**: Column containing unique book identifiers
- **Author Name**: Column containing author information (optional)
- **Book Title**: Column containing book titles (optional)

### Current Books Files
Same format as original books files, but these represent the current inventory.

### Supported Column Names
The system automatically detects columns based on these keywords:
- **Accession Number**: "acc", "accession", "no", "number"
- **Author**: "author", "name"
- **Title**: "title", "book"

## Database Schema

### Books Table
```sql
CREATE TABLE books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    acc_no TEXT UNIQUE NOT NULL,
    author_name TEXT,
    title TEXT,
    found INTEGER DEFAULT 0,
    import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    import_source TEXT,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Extra Books Table
```sql
CREATE TABLE extra_books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    acc_no TEXT,
    author_name TEXT,
    title TEXT,
    import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    source_file TEXT
);
```

### Import History Table
```sql
CREATE TABLE import_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    source_file TEXT,
    total_books INTEGER,
    found_books INTEGER,
    missing_books INTEGER,
    extra_books INTEGER,
    status TEXT
);
```

## Application Tabs

### 1. Import Data Tab
- **File Selection**: Add/remove Excel files with current books
- **Import Progress**: Real-time progress tracking
- **Import Button**: Process current books against original database

### 2. Database Management Tab
- **Original Files**: Manage Excel files with original book data
- **Database Building**: Create master database from original files
- **Database Information**: Display database status and statistics

### 3. Reports & Export Tab
- **Export Options**: Multiple report types available
- **Statistics Display**: Real-time counts and percentages
- **Import History**: Complete audit trail of all operations

### 4. Settings Tab
- **Database Management**: Clear data or reset found status
- **About Section**: System information and features

## Key Features Explained

### Automatic Found Status Tracking
- When importing current books, the system automatically:
  - Sets `found = 1` for books that exist in original database
  - Keeps `found = 0` for books not found in current inventory
  - Records extra books separately

### Extra Books Detection
- Books in current inventory that don't exist in original database
- Stored separately with source file information
- Can be exported for review

### Import History Tracking
- Every import operation is recorded with:
  - Timestamp
  - Source files
  - Statistics (total, found, missing, extra)
  - Status (success/failure)

### Progress Tracking
- Real-time progress bars during operations
- Status messages for current operations
- Percentage completion indicators

## Export Features

### Missing Books Report
- Excel file with books not found in current inventory
- Formatted with red headers for easy identification
- Includes accession number, author, and title

### Extra Books Report
- Excel file with books not in original database
- Formatted with orange headers
- Includes source file information

### Complete Report
- Comprehensive Excel file with multiple sheets:
  - **All Books Sheet**: Complete inventory with color-coded status
  - **Summary Sheet**: Statistics and percentages
- Color coding: Green for found, Red for missing

## Error Handling

### File Processing
- Graceful handling of corrupted Excel files
- Warning messages for unreadable files
- Continues processing other files if one fails

### Database Operations
- Transaction-based operations for data integrity
- Rollback on errors to prevent partial updates
- Detailed error messages for troubleshooting

### User Interface
- Input validation for all user actions
- Confirmation dialogs for destructive operations
- Status bar updates for all operations

## Performance Optimizations

### Multi-threading
- Database operations run in separate threads
- UI remains responsive during long operations
- Progress updates via thread-safe callbacks

### Memory Management
- Efficient pandas DataFrame handling
- Proper cleanup of Excel file connections
- Optimized SQLite queries

## Troubleshooting

### Common Issues

1. **"Database not built yet" Error**
   - Solution: Build original database first before importing current books

2. **Excel File Not Reading**
   - Check file format (should be .xlsx or .xls)
   - Ensure file is not corrupted
   - Verify column names contain expected keywords

3. **No Books Found**
   - Check if accession number column is properly identified
   - Verify data format in Excel files
   - Ensure files contain valid data

4. **Export Fails**
   - Check if target directory is writable
   - Ensure sufficient disk space
   - Close any open Excel files with same name

### Debug Information
- Check status bar for current operation status
- Review import history for operation details
- Use database information section for verification

## System Requirements

### Software
- Python 3.7 or higher
- Windows/Linux/macOS compatible
- SQLite3 (included with Python)

### Dependencies
```
pandas>=1.3.0
openpyxl>=3.0.0
Pillow>=8.0.0
tkinter (usually included with Python)
```

### Hardware
- Minimum 4GB RAM
- 100MB free disk space
- Any modern processor

## Future Enhancements

### Planned Features
- **Batch Processing**: Process multiple file sets simultaneously
- **Advanced Filtering**: Filter books by various criteria
- **Data Validation**: Enhanced input validation and error checking
- **Backup/Restore**: Database backup and restore functionality
- **User Management**: Multi-user support with permissions
- **API Integration**: Connect with library management systems

### Technical Improvements
- **Performance**: Optimize for larger datasets
- **UI Enhancements**: Additional themes and customization
- **Reporting**: More report types and formats
- **Data Export**: Support for additional file formats

## Support and Maintenance

### Regular Maintenance
- Clear import history periodically
- Backup database files regularly
- Update Excel files as needed

### Best Practices
- Always build original database first
- Use consistent file naming conventions
- Keep backup copies of important data
- Test with sample data before production use

## License and Attribution

Developed for Malnad College of Engineering
Version 2.0 - Enhanced Library Stock Check System

For technical support or feature requests, please contact the development team.

---

**Note**: This system is designed to handle large-scale library inventory management efficiently. Always test with sample data before using with production data. 