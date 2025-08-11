# Enhanced Library Stock Check System - Installation Guide

## Quick Start

### 1. Install Python Dependencies
```bash
pip install pandas openpyxl pillow
```

### 2. Download Required Files
- `enhanced_library_app.py` - Main application
- `mce_logo.png` - Application logo (optional)
- `mce_logo.ico` - Application icon (optional)

### 3. Run the Application
```bash
python enhanced_library_app.py
```

## Step-by-Step Installation

### Step 1: Verify Python Installation
```bash
python --version
```
Ensure you have Python 3.7 or higher installed.

### Step 2: Install Dependencies
```bash
pip install -r requirements_enhanced.txt
```

### Step 3: Test the System
```bash
python test_enhanced_system.py
```

### Step 4: Launch the Application
```bash
python enhanced_library_app.py
```

## Usage Workflow

### 1. Build Original Database
1. Launch the application
2. Go to "Database Management" tab
3. Add Excel files with original books
4. Click "BUILD ORIGINAL DATABASE"

### 2. Import Current Books
1. Go to "Import Data" tab
2. Add Excel files with current books
3. Click "IMPORT CURRENT BOOKS"

### 3. Generate Reports
1. Go to "Reports & Export" tab
2. Export missing books, extra books, or complete report

## File Structure
```
LIB/
├── enhanced_library_app.py      # Main application
├── test_enhanced_system.py      # Test script
├── requirements_enhanced.txt     # Dependencies
├── README_Enhanced_Library_System.md  # Detailed documentation
├── INSTALLATION_GUIDE.md        # This file
├── mce_logo.png                 # Application logo (optional)
└── mce_logo.ico                 # Application icon (optional)
```

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError: No module named 'pandas'**
   ```bash
   pip install pandas openpyxl pillow
   ```

2. **Excel files not reading**
   - Ensure files are .xlsx or .xls format
   - Check column names contain expected keywords

3. **Application not launching**
   - Verify Python installation
   - Check all dependencies are installed
   - Run test script first

### System Requirements
- Python 3.7+
- 4GB RAM minimum
- 100MB free disk space
- Windows/Linux/macOS compatible

## Support
For technical support, refer to the detailed documentation in `README_Enhanced_Library_System.md` 