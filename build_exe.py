import PyInstaller.__main__
import os
import sys

def build_exe():
    """Build the executable file for the Library Stock Verification application"""
    
    print("🔨 Building Library Stock Verification Executable")
    print("=" * 50)
    
    # Check if required files exist
    required_files = [
        'enhanced_library_app.py',
        'mce_logo.ico',
        'mce_logo.png'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ Missing required files: {missing_files}")
        print("💡 Make sure all required files are in the current directory")
        return False
    
    print("✅ All required files found")
    
    # PyInstaller arguments
    args = [
        'enhanced_library_app.py',
        '--onefile',
        '--windowed',
        '--icon=mce_logo.ico',
        '--name=Library_Stock_Verification',
        '--add-data=mce_logo.ico;.',
        '--add-data=mce_logo.png;.',
        '--hidden-import=pandas',
        '--hidden-import=openpyxl',
        '--hidden-import=PIL',
        '--hidden-import=sqlite3',
        '--hidden-import=tkinter',
        '--hidden-import=threading',
        '--hidden-import=queue',
        '--hidden-import=datetime',
        '--hidden-import=math',
        '--hidden-import=os',
        '--hidden-import=sys',
        '--hidden-import=time',
        '--clean',
        '--noconfirm'
    ]
    
    try:
        print("🔨 Starting build process...")
        PyInstaller.__main__.run(args)
        
        # Check if build was successful
        exe_path = os.path.join('dist', 'Library_Stock_Verification.exe')
        if os.path.exists(exe_path):
            print(f"✅ Executable created successfully!")
            print(f"📁 Location: {os.path.abspath(exe_path)}")
            print(f"📏 Size: {os.path.getsize(exe_path) / (1024*1024):.2f} MB")
            return True
        else:
            print("❌ Executable not found after build")
            return False
            
    except Exception as e:
        print(f"❌ Build failed: {e}")
        return False

if __name__ == "__main__":
    build_exe() 