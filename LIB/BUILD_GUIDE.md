# 🚀 Library Stock Verification - Build Guide

## 📋 Prerequisites

Before building the executable, ensure you have the following:

### 1. Python Environment
- Python 3.8 or higher
- Virtual environment (recommended)

### 2. Required Files
Make sure these files are in your project directory:
- `enhanced_library_app.py` (main application)
- `mce_logo.ico` (application icon)
- `mce_logo.png` (logo image)

## 🔧 Installation Steps

### Step 1: Set up Virtual Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
```

### Step 2: Install Dependencies
```bash
# Install build requirements
pip install -r requirements_build.txt

# Or install manually:
pip install pandas openpyxl Pillow pyinstaller
```

### Step 3: Verify Files
```bash
# Check if all required files exist
python build_exe.py
```

## 🏗️ Building the Executable

### Method 1: Using the Build Script (Recommended)
```bash
python build_exe.py
```

### Method 2: Manual PyInstaller Command
```bash
pyinstaller --onefile --windowed --icon=mce_logo.ico --name=Library_Stock_Verification --add-data="mce_logo.ico;." --add-data="mce_logo.png;." enhanced_library_app.py
```

## 📁 Output

After successful build, you'll find:
- **Executable**: `dist/Library_Stock_Verification.exe`
- **Build files**: `build/` directory
- **Spec file**: `Library_Stock_Verification.spec`

## 🧪 Testing the Executable

1. Navigate to the `dist` folder
2. Run `Library_Stock_Verification.exe`
3. Verify the application starts correctly
4. Test all functionality (import, export, etc.)

## 📦 Distribution

### For Distribution:
1. Copy `Library_Stock_Verification.exe` to a new folder
2. Include the README file
3. Create a zip file for distribution

### File Structure for Distribution:
```
Library_Stock_Verification/
├── Library_Stock_Verification.exe
├── README.md
└── Sample_Excel_Files/
    └── (optional sample files)
```

## 🔍 Troubleshooting

### Common Issues:

#### 1. "Missing required files" error
- Ensure all required files are in the project directory
- Check file names and extensions

#### 2. PyInstaller not found
```bash
pip install pyinstaller
```

#### 3. Large executable size
- This is normal for Python applications
- The executable includes all dependencies

#### 4. Application crashes on startup
- Check if all dependencies are included
- Verify file paths in the code

#### 5. Icon not showing
- Ensure `mce_logo.ico` is in the project directory
- Check icon file format and size

## 🛠️ Advanced Configuration

### Customizing the Build:

#### Change executable name:
```bash
pyinstaller --name=YourAppName enhanced_library_app.py
```

#### Add additional files:
```bash
pyinstaller --add-data="additional_file.txt;." enhanced_library_app.py
```

#### Create a single directory instead of single file:
```bash
pyinstaller --onedir enhanced_library_app.py
```

#### Exclude unnecessary modules:
```bash
pyinstaller --exclude-module=matplotlib enhanced_library_app.py
```

## 📊 Build Information

- **Target Platform**: Windows
- **Python Version**: 3.8+
- **Dependencies**: pandas, openpyxl, Pillow, tkinter
- **Estimated Size**: 50-100 MB
- **Build Time**: 2-5 minutes

## 🎯 Success Criteria

A successful build should:
1. ✅ Create `Library_Stock_Verification.exe`
2. ✅ Executable runs without errors
3. ✅ All features work correctly
4. ✅ Application icon displays properly
5. ✅ No missing dependency errors

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section
2. Verify all prerequisites are met
3. Ensure clean Python environment
4. Try rebuilding with `--clean` flag

---

**Happy Building! 🚀** 