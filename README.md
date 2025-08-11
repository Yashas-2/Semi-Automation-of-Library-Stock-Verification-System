# 📚 Library Stock Verification System

A comprehensive library management system designed for Malnad College of Engineering to track and verify library book inventory using Excel files and SQLite database.

## 🎯 Features

### 📊 Core Functionality
- **Original Books Management**: Import and manage the complete library catalog
- **Scanned Books Processing**: Compare current inventory with original catalog
- **Missing Books Detection**: Identify books not found in current inventory
- **Extra Books Reporting**: Find books in current inventory not in original catalog
- **Comprehensive Reports**: Export detailed reports in Excel format

### 🖥️ User Interface
- **Modern GUI**: Clean, professional interface with dark theme
- **Tabbed Interface**: Organized workflow with separate tabs for different functions
- **Progress Tracking**: Real-time progress bars for long operations
- **Status Updates**: Clear feedback on all operations

### 📈 Reporting & Export
- **Missing Books Report**: Excel export of books not found
- **Extra Books Report**: Excel export of books not in original catalog
- **Complete Report**: Comprehensive inventory with status indicators
- **Import History**: Track all import operations

## 🚀 Quick Start

### Prerequisites
- Windows 10/11
- No Python installation required (standalone executable)

### Installation
1. Download the `Library_Stock_Verification.exe` file
2. Place it in a folder of your choice
3. Double-click to run

### First Time Setup
1. **Prepare Excel Files**: Ensure your Excel files have these columns:
   - `Accn No` (Accession Number)
   - `Authors` (Author names)
   - `Title` (Book titles)

2. **Import Original Books**:
   - Go to "Original Books" tab
   - Click "Import" to add Excel files
   - Click "BUILD ORIGINAL DATABASE"
   - Wait for completion

3. **Process Current Books**:
   - Go to "Scanned Books" tab
   - Click "Import" to add current inventory files
   - Click "IMPORT CURRENT BOOKS"
   - Review results

## 📋 Detailed Usage Guide

### Step 1: Original Books Setup

#### 1.1 Import Original Books
- Navigate to the "Original Books" tab
- Click "Import" button
- Select your Excel files containing the complete library catalog
- Files should have columns: `Accn No`, `Authors`, `Title`

#### 1.2 Build Database
- Click "BUILD ORIGINAL DATABASE" button
- Monitor progress in the "Build Progress" section
- Wait for "Database built successfully!" message
- Check "Build Information" for total books count

### Step 2: Current Books Processing

#### 2.1 Import Current Books
- Go to "Scanned Books" tab
- Click "Import" button
- Select Excel files with current inventory
- Can process multiple files at once

#### 2.2 Process and Compare
- Click "IMPORT CURRENT BOOKS" button
- System will compare with original database
- Results show: Found, Missing, and Extra books
- Review the summary popup

### Step 3: Generate Reports

#### 3.1 Missing Books Report
- Go to "Reports & Export" tab
- Click "Export Missing Books"
- Choose save location
- Excel file will contain all missing books

#### 3.2 Extra Books Report
- Click "Export Extra Books"
- Save the file
- Contains books found but not in original catalog

#### 3.3 Complete Report
- Click "Export Complete Report"
- Comprehensive report with all books and their status
- Includes summary statistics

## 📊 Excel File Format

### Required Format
Your Excel files must have these exact column names:

| Column Name | Description | Required |
|-------------|-------------|----------|
| `Accn No` | Accession Number | ✅ Yes |
| `Authors` | Author Names | ⚠️ Optional |
| `Title` | Book Titles | ⚠️ Optional |

### Example Excel Structure
```
| Accn No | Authors           | Title                    |
|----------|-------------------|--------------------------|
| M000001  | Frank K.D.Graham | Network Analysis         |
| M000002  | M.G. Say         | Electrical Machines      |
| M000003  | John Smith       | Computer Science         |
```

### Tips for Excel Files
- **Column Names**: Must match exactly (case-sensitive)
- **Data Format**: Text format recommended for accession numbers
- **Empty Cells**: Will be filled with "N/A"
- **Multiple Sheets**: All sheets will be processed
- **File Types**: Supports `.xlsx` and `.xls` formats

## 🛠️ Advanced Features

### Database Management
- **Clear All Data**: Reset entire database (Settings tab)
- **Reset Found Status**: Mark all books as not found
- **Import History**: View all previous import operations

### Statistics Tracking
- **Real-time Stats**: View current counts in Reports tab
- **Import History**: Track all operations with timestamps
- **Progress Monitoring**: Visual progress bars for all operations

### Export Options
- **Formatted Reports**: Professional Excel formatting
- **Color Coding**: Found books in green, missing in red
- **Auto-sizing**: Columns automatically sized to content
- **Multiple Sheets**: Summary and detailed data sheets

## 🔧 Troubleshooting

### Common Issues

#### 1. "Please build the original database first"
- **Solution**: Go to "Original Books" tab and build the database first
- **Check**: Ensure you have imported Excel files before building

#### 2. "Total books: 0" after building database
- **Solution**: Check your Excel file format
- **Verify**: Column names must be exactly `Accn No`, `Authors`, `Title`
- **Test**: Use the diagnostic tools provided

#### 3. Excel files not reading properly
- **Check**: File format (.xlsx or .xls)
- **Verify**: Column names match exactly
- **Test**: Open file in Excel to ensure it's not corrupted

#### 4. Application crashes
- **Restart**: Close and reopen the application
- **Check**: Ensure sufficient disk space
- **Verify**: No other applications using the database

#### 5. Export fails
- **Check**: Write permissions in target folder
- **Verify**: Excel file not open in another application
- **Try**: Different save location

### Performance Tips
- **Large Files**: Process files with < 10,000 rows for best performance
- **Memory**: Close other applications when processing large files
- **Storage**: Ensure sufficient disk space for database and exports

## 📁 File Structure

### Application Files
```
Library_Stock_Verification/
├── Library_Stock_Verification.exe    # Main executable
├── library_stock.db                  # SQLite database (auto-created)
├── README.md                         # This file
└── Sample_Excel_Files/              # Example files (optional)
```

### Database Structure
- **books**: Main catalog with found status
- **extra_books**: Books not in original catalog
- **import_history**: Track of all operations

## 🔒 Data Security

### Local Storage
- All data stored locally on your computer
- No internet connection required
- Database file can be backed up manually

### Backup Recommendations
- **Regular Backups**: Copy `library_stock.db` file
- **Excel Backups**: Keep original Excel files safe
- **Export Backups**: Save important reports

## 📞 Support

### Getting Help
1. **Check this README** for common solutions
2. **Review error messages** carefully
3. **Test with sample data** first
4. **Contact support** with specific error details

### System Requirements
- **OS**: Windows 10/11
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 100MB free space
- **Display**: 1024x768 minimum resolution

## 🎓 About

**Library Stock Verification System**
- **Version**: 2.0
- **Developer**: Malnad College of Engineering
- **Purpose**: Library inventory management and verification
- **Technology**: Python, Tkinter, SQLite, Pandas

---

**Thank you for using Library Stock Verification System! 📚** 