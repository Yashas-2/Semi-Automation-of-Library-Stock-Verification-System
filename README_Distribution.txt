LIBRARY STOCK CHECK SYSTEM
==========================

Version: 1.0.0
Developed by: Malnad College of Engineering

DESCRIPTION
-----------
This is a standalone Windows application for checking library stock by comparing two databases:
- Database A: Contains books with accession numbers, author names, and titles
- Database B: Contains reference accession numbers

The application identifies missing books and exports them to Excel files.

INSTALLATION & USAGE
--------------------
1. No installation required! This is a standalone executable.
2. Simply double-click "Library Stock Check.exe" to run the application.
3. No Python, libraries, or additional software needed.

SYSTEM REQUIREMENTS
------------------
- Windows 7/8/10/11 (64-bit)
- At least 100MB free disk space
- 4GB RAM recommended for large datasets

FEATURES
--------
✓ Modern GUI with professional design
✓ Splash screen with animated loading
✓ Support for multiple Excel files
✓ Progress tracking with percentage display
✓ Export missing books to formatted Excel files
✓ Hover effects and rounded button corners
✓ Clear all functionality
✓ Status updates and error handling

FILE PREPARATION
---------------
Database A Excel Files (6 sheets):
- Should contain columns for: Accession Number, Author Name, Title
- Column names can be: 'acc', 'accession', 'no', 'author', 'name', 'title', 'book'
- Multiple sheets per file are supported

Database B Excel Files (60 sheets):
- Should contain columns for: Accession Number only
- Column names can be: 'acc', 'accession', 'no'
- Multiple sheets per file are supported

USAGE INSTRUCTIONS
------------------
1. Launch the application
2. Add Database A files (your library stock)
3. Add Database B files (reference database)
4. Click "PROCESS DATABASES" to start comparison
5. Monitor progress with the progress bar
6. View statistics (Total/Found/Missing)
7. Click "EXPORT MISSING BOOKS" to save results

EXPORT FEATURES
--------------
- Exports missing books to Excel (.xlsx) format
- Formatted headers with professional styling
- Auto-adjusted column widths
- Frozen header row for easy navigation
- Prompts for save location

TROUBLESHOOTING
---------------
- If the application doesn't start, ensure you have Windows 7 or later
- For large files, processing may take several minutes
- Ensure Excel files are not open in other applications
- Check that Excel files contain the required columns

SUPPORT
-------
For technical support, contact:
Malnad College of Engineering
Library Department

COPYRIGHT
---------
Copyright © 2024 Malnad College of Engineering
All rights reserved.

This software is provided as-is without any warranty. 