import sqlite3
import pandas as pd
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk, ImageDraw, ImageFont
import time
import threading
import openpyxl
from openpyxl.styles import PatternFill, Font
from openpyxl.utils import get_column_letter
import os
import sys
import math
from datetime import datetime
import queue
import subprocess
import platform

class EnhancedLibraryStockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Stock Verification - Malnad College of Engineering")
        self.root.geometry("1400x900")
        self.root.configure(bg="#2c3e50")
        
        # Set window to maximize
        self.root.state('zoomed')
        
        # Set application icon
        self.set_application_icon()
        
        # Thread-safe database connection
        self.db_path = 'library_stock.db'
        self.create_tables()
        
        # Thread communication
        self.result_queue = queue.Queue()
        
        # Logo and animation variables
        self.logo_img = None
        self.logo_frames = []
        self.current_frame = 0
        self.animation_running = False
        
        # Colors
        self.bg_color = "#2c3e50"
        self.header_color = "#1a5276"
        self.button_color = "#2874a6"
        self.button_hover_color = "#3498db"
        self.highlight_color = "#e74c3c"
        self.found_color = "#27ae60"
        self.found_hover_color = "#2ecc71"
        self.missing_color = "#e74c3c"
        self.missing_hover_color = "#c0392b"
        self.text_color = "#ffffff"
        self.success_color = "#27ae60"
        self.warning_color = "#f39c12"
        
        # Fonts
        self.title_font = ("Helvetica", 28, "bold")
        self.subtitle_font = ("Helvetica", 16)
        self.button_font = ("Helvetica", 12, "bold")
        self.tree_font = ("Helvetica", 11)
        
        # Import tracking
        self.import_history = []
        self.extra_books = []
        
        # Show splash screen
        self.show_splash()
    
    def get_db_connection(self):
        """Create a new database connection for the current thread"""
        return sqlite3.connect(self.db_path)
    
    def set_application_icon(self):
        try:
            if getattr(sys, 'frozen', False):
                application_path = sys._MEIPASS
            else:
                application_path = os.path.dirname(os.path.abspath(__file__))
            
            icon_path = os.path.join(application_path, 'mce_logo.ico')
            self.root.iconbitmap(icon_path)
        except Exception as e:
            print(f"Could not load icon: {e}")
    
    def create_tables(self):
        conn = self.get_db_connection()
        cursor = conn.cursor()
        
        # Main books table with enhanced structure
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                "Accn No" TEXT UNIQUE NOT NULL,
                Authors TEXT,
                Title TEXT,
                found INTEGER DEFAULT 0,
                import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                import_source TEXT,
                last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Import history table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS import_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                source_file TEXT,
                total_books INTEGER,
                found_books INTEGER,
                missing_books INTEGER,
                extra_books INTEGER,
                status TEXT
            )
        ''')
        
        # Extra books table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS extra_books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                "Accn No" TEXT,
                Authors TEXT,
                Title TEXT,
                import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                source_file TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def load_logo_image(self, size=(300, 300)):
        try:
            if getattr(sys, 'frozen', False):
                application_path = sys._MEIPASS
            else:
                application_path = os.path.dirname(os.path.abspath(__file__))
            
            logo_path = os.path.join(application_path, 'mce_logo.png')
            img = Image.open(logo_path)
            img = img.resize(size, Image.LANCZOS)
            return ImageTk.PhotoImage(img)
        except Exception as e:
            print(f"Error loading logo: {e}")
            img = Image.new('RGB', size, color=self.header_color)
            draw = ImageDraw.Draw(img)
            font = ImageFont.truetype("arial.ttf", 40) if sys.platform == 'win32' else ImageFont.load_default()
            draw.text((50, 120), "MCE\nLibrary", fill="white", font=font)
            return ImageTk.PhotoImage(img)
    
    def create_animation_frames(self):
        try:
            if getattr(sys, 'frozen', False):
                application_path = sys._MEIPASS
            else:
                application_path = os.path.dirname(os.path.abspath(__file__))
            
            logo_path = os.path.join(application_path, 'mce_logo.png')
            base_img = Image.open(logo_path)
            
            for i in range(10):
                bg = Image.new('RGBA', (300, 300), self.bg_color)
                logo_resized = base_img.resize((200, 200), Image.LANCZOS)
                offset = ((300 - 200) // 2, (300 - 200) // 2 - 30)
                bg.paste(logo_resized, offset)
                
                circle_center = (150, 250)
                radius = 20
                angle = i * 36
                
                draw = ImageDraw.Draw(bg)
                start_angle = angle
                end_angle = angle + 270
                
                bbox = (circle_center[0] - radius, circle_center[1] - radius,
                       circle_center[0] + radius, circle_center[1] + radius)
                draw.arc(bbox, start=start_angle, end=end_angle, fill="white", width=3)
                
                self.logo_frames.append(ImageTk.PhotoImage(bg))
        except Exception as e:
            print(f"Error creating animation frames: {e}")
            img = Image.new('RGB', (300, 300), color=self.header_color)
            draw = ImageDraw.Draw(img)
            font = ImageFont.truetype("arial.ttf", 40) if sys.platform == 'win32' else ImageFont.load_default()
            draw.text((50, 120), "MCE\nLibrary", fill="white", font=font)
            self.logo_frames = [ImageTk.PhotoImage(img)]
    
    def show_splash(self):
        self.splash = tk.Toplevel(self.root)
        self.splash.overrideredirect(True)
        self.splash.geometry("700x700+{}+{}".format(
            self.root.winfo_screenwidth()//2 - 350,
            self.root.winfo_screenheight()//2 - 350
        ))
        self.splash.configure(bg=self.bg_color)
        
        self.create_animation_frames()
        
        self.logo_label = tk.Label(self.splash, image=self.logo_frames[0], bg=self.bg_color)
        self.logo_label.pack(pady=20)
        
        self.college_label = tk.Label(
            self.splash, 
            text="Malnad College of Engineering", 
            font=("Helvetica", 28, "bold"), 
            fg=self.text_color, 
            bg=self.bg_color,
            wraplength=650
        )
        self.college_label.pack(pady=10)
        
        self.system_label = tk.Label(
            self.splash, 
            text="Library Stock Verification", 
            font=("Helvetica", 16), 
            fg=self.text_color, 
            bg=self.bg_color
        )
        self.system_label.pack(pady=8)
        
        self.progress = ttk.Progressbar(
            self.splash, 
            orient="horizontal", 
            length=500, 
            mode="determinate"
        )
        self.progress.pack(pady=30)
        
        self.animate_logo()
        self.root.after(3000, self.close_splash)
    
    def animate_logo(self):
        if self.current_frame < len(self.logo_frames) - 1:
            self.current_frame += 1
        else:
            self.current_frame = 0
            
        self.logo_label.config(image=self.logo_frames[self.current_frame])
        self.splash.after(100, self.animate_logo)
    
    def close_splash(self):
        self.splash.destroy()
        self.create_main_ui() 

    def create_main_ui(self):
        self.main_frame = tk.Frame(self.root, bg=self.bg_color)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.create_header()
        
        self.body_frame = tk.Frame(self.main_frame, bg=self.bg_color)
        self.body_frame.pack(fill=tk.BOTH, expand=True)
        
        self.create_notebook()
        
        self.status_bar = tk.Label(
            self.root, 
            text="Ready", 
            bd=1, 
            relief=tk.SUNKEN, 
            anchor=tk.W,
            font=("Helvetica", 10),
            bg="#34495e",
            fg="white"
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def create_header(self):
        self.header_frame = tk.Frame(self.main_frame, bg=self.header_color)
        self.header_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.logo_img = self.load_logo_image(size=(80, 80))
        
        self.logo_header = tk.Label(
            self.header_frame, 
            image=self.logo_img, 
            bg=self.header_color
        )
        self.logo_header.pack(side=tk.LEFT, padx=20)
        
        title_frame = tk.Frame(self.header_frame, bg=self.header_color)
        title_frame.pack(side=tk.LEFT, fill=tk.Y, expand=True)
        
        self.system_title = tk.Label(
            title_frame, 
            text="Library Stock Verification ", 
            font=("Helvetica", 24, "bold"), 
            fg=self.text_color, 
            bg=self.header_color
        )
        self.system_title.pack(anchor="center", pady=20)
    
    def create_notebook(self):
        self.notebook = ttk.Notebook(self.body_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create tabs - First tab for original books, second for scanned books
        self.create_database_tab()
        self.create_import_tab()
        self.create_reports_tab()
        self.create_settings_tab()
        
        # Configure notebook style
        style = ttk.Style()
        style.configure("TNotebook", background=self.bg_color)
        style.configure("TNotebook.Tab", background=self.button_color, foreground="black")  # Changed to black
        style.map("TNotebook.Tab", background=[("selected", self.found_color)])
    
    def create_import_tab(self):
        self.import_frame = tk.Frame(self.notebook, bg=self.bg_color)
        self.notebook.add(self.import_frame, text="Current Inventory")
        
        # Import section
        import_section = tk.LabelFrame(
            self.import_frame,
            text="Import Current Inventory",
            font=self.subtitle_font,
            bg=self.bg_color,
            fg=self.text_color,
            padx=10,
            pady=10
        )
        import_section.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # File selection
        file_frame = tk.Frame(import_section, bg=self.bg_color)
        file_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(
            file_frame,
            text="Select Excel files with current inventory:",
            font=("Helvetica", 12),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(anchor="w")
        
        # File listbox
        listbox_frame = tk.Frame(file_frame, bg=self.bg_color)
        listbox_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self.import_files_listbox = tk.Listbox(
            listbox_frame,
            height=6,
            font=("Helvetica", 10),
            selectmode=tk.EXTENDED,
            bg="#ffffff",
            fg="#2c3e50",
            selectbackground=self.button_color,
            selectforeground="white"
        )
        self.import_files_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(listbox_frame, orient=tk.VERTICAL)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.import_files_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.import_files_listbox.yview)
        
        # Buttons
        button_frame = tk.Frame(import_section, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=10)
        
        self.create_hover_button(
            button_frame,
            text="Import",
            command=self.browse_import_files,
            bg_color=self.button_color,
            hover_color=self.button_hover_color,
            font=self.button_font
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.create_hover_button(
            button_frame,
            text="Remove Selected",
            command=self.remove_import_files,
            bg_color=self.missing_color,
            hover_color=self.missing_hover_color,
            font=self.button_font
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.create_hover_button(
            button_frame,
            text="Clear All",
            command=self.clear_import_files,
            bg_color=self.highlight_color,
            hover_color="#c0392b",
            font=self.button_font
        ).pack(side=tk.LEFT)
        
        # Import button
        import_button_frame = tk.Frame(import_section, bg=self.bg_color)
        import_button_frame.pack(fill=tk.X, pady=20)
        
        self.create_hover_button(
            import_button_frame,
            text="Import Current Inventory",
            command=self.import_current_books,
            bg_color=self.found_color,
            hover_color=self.found_hover_color,
            font=("Helvetica", 14, "bold"),
            padx=25,
            pady=12
        ).pack(fill=tk.X)
        
        # Progress section
        progress_section = tk.LabelFrame(
            self.import_frame,
            text="Processing Progress",
            font=self.subtitle_font,
            bg=self.bg_color,
            fg=self.text_color,
            padx=10,
            pady=10
        )
        progress_section.pack(fill=tk.X, padx=10, pady=10)
        
        self.import_progress = ttk.Progressbar(
            progress_section,
            orient="horizontal",
            length=800,
            mode="determinate"
        )
        self.import_progress.pack(fill=tk.X, pady=(10, 5))
        
        self.import_progress_label = tk.Label(
            progress_section,
            text="0%",
            font=("Helvetica", 14, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.import_progress_label.pack(pady=(0, 10))
        
        self.import_status_label = tk.Label(
            progress_section,
            text="Ready to process",
            font=("Helvetica", 12),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.import_status_label.pack()
    
    def create_database_tab(self):
        self.database_frame = tk.Frame(self.notebook, bg=self.bg_color)
        self.notebook.add(self.database_frame, text="Original Books")
        
        # Database section
        db_section = tk.LabelFrame(
            self.database_frame,
            text="Original Inventory ",
            font=self.subtitle_font,
            bg=self.bg_color,
            fg=self.text_color,
            padx=10,
            pady=10
        )
        db_section.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # File selection for original books
        file_frame = tk.Frame(db_section, bg=self.bg_color)
        file_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(
            file_frame,
            text="Select Excel files containing master inventory:", 
            font=("Helvetica", 12),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(anchor="w")
        
        # File listbox
        listbox_frame = tk.Frame(file_frame, bg=self.bg_color)
        listbox_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self.original_files_listbox = tk.Listbox(
            listbox_frame,
            height=6,
            font=("Helvetica", 10),
            selectmode=tk.EXTENDED,
            bg="#ffffff",
            fg="#2c3e50",
            selectbackground=self.button_color,
            selectforeground="white"
        )
        self.original_files_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(listbox_frame, orient=tk.VERTICAL)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.original_files_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.original_files_listbox.yview)
        
        # Buttons
        button_frame = tk.Frame(db_section, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=10)
        
        self.create_hover_button(
            button_frame,
            text="Import",
            command=self.browse_original_files,
            bg_color=self.button_color,
            hover_color=self.button_hover_color,
            font=self.button_font
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.create_hover_button(
            button_frame,
            text="Remove Selected",
            command=self.remove_original_files,
            bg_color=self.missing_color,
            hover_color=self.missing_hover_color,
            font=self.button_font
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.create_hover_button(
            button_frame,
            text="Clear All",
            command=self.clear_original_files,
            bg_color=self.highlight_color,
            hover_color="#c0392b",
            font=self.button_font
        ).pack(side=tk.LEFT)
        
        # Process button
        process_button_frame = tk.Frame(db_section, bg=self.bg_color)
        process_button_frame.pack(fill=tk.X, pady=20)
        
        self.create_hover_button(
            process_button_frame,
            text="BUILD ORIGINAL DATABASE",
            command=self.build_original_database,
            bg_color=self.found_color,
            hover_color=self.found_hover_color,
            font=("Helvetica", 14, "bold"),
            padx=25,
            pady=12
        ).pack(fill=tk.X)
        
        # Database info
        info_section = tk.LabelFrame(
            self.database_frame,
            text="Database Information",
            font=self.subtitle_font,
            bg=self.bg_color,
            fg=self.text_color,
            padx=10,
            pady=10
        )
        info_section.pack(fill=tk.X, padx=10, pady=10)
        
        self.db_info_label = tk.Label(
            info_section,
            text="Master database not created yet",
            font=("Helvetica", 12),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.db_info_label.pack()
        
        # Progress section for database building
        progress_section = tk.LabelFrame(
            self.database_frame,
            text="Database Build Progress",
            font=self.subtitle_font,
            bg=self.bg_color,
            fg=self.text_color,
            padx=10,
            pady=10
        )
        progress_section.pack(fill=tk.X, padx=10, pady=10)
        
        self.db_progress = ttk.Progressbar(
            progress_section,
            orient="horizontal",
            length=800,
            mode="determinate"
        )
        self.db_progress.pack(fill=tk.X, pady=(10, 5))
        
        self.db_progress_label = tk.Label(
            progress_section,
            text="0%",
            font=("Helvetica", 14, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.db_progress_label.pack(pady=(0, 10))
        
        self.db_status_label = tk.Label(
            progress_section,
            text="Ready to create master database",
            font=("Helvetica", 12),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.db_status_label.pack()
    
    def create_reports_tab(self):
        self.reports_frame = tk.Frame(self.notebook, bg=self.bg_color)
        self.notebook.add(self.reports_frame, text="Reports & Export")
        
        # Reports section
        reports_section = tk.LabelFrame(
            self.reports_frame,
            text="Generate Verification Reports",
            font=self.subtitle_font,
            bg=self.bg_color,
            fg=self.text_color,
            padx=10,
            pady=10
        )
        reports_section.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Report buttons
        button_frame = tk.Frame(reports_section, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=10)
        
        self.create_hover_button(
            button_frame,
            text="Export Missing Items",
            command=self.export_missing_books,
            bg_color=self.missing_color,
            hover_color=self.missing_hover_color,
            font=self.button_font,
            padx=20,
            pady=10
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.create_hover_button(
            button_frame,
            text="Export Extra Books",
            command=self.export_extra_books,
            bg_color=self.warning_color,
            hover_color="#e67e22",
            font=self.button_font,
            padx=20,
            pady=10
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.create_hover_button(
            button_frame,
            text="Export Complete Verification Report",
            command=self.export_complete_report,
            bg_color=self.button_color,
            hover_color=self.button_hover_color,
            font=self.button_font,
            padx=20,
            pady=10
        ).pack(side=tk.LEFT)
        
        # Statistics section
        stats_section = tk.LabelFrame(
            self.reports_frame,
            text="Verification Statistics",
            font=self.subtitle_font,
            bg=self.bg_color,
            fg=self.text_color,
            padx=10,
            pady=10
        )
        stats_section.pack(fill=tk.X, padx=10, pady=10)
        
        self.stats_label = tk.Label(
            stats_section,
            text="Total: 0 | Found: 0 | Missing: 0 | Extra: 0",
            font=("Helvetica", 12, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.stats_label.pack()
        
        # Import history
        history_section = tk.LabelFrame(
            self.reports_frame,
            text="Processing History",
            font=self.subtitle_font,
            bg=self.bg_color,
            fg=self.text_color,
            padx=10,
            pady=10
        )
        history_section.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # History treeview
        columns = ("Date", "File", "Total", "Found", "Missing", "Extra", "Status")
        self.history_tree = ttk.Treeview(history_section, columns=columns, show="headings", height=8)
        
        for col in columns:
            self.history_tree.heading(col, text=col)
            self.history_tree.column(col, width=100)
        
        self.history_tree.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar for history
        history_scrollbar = ttk.Scrollbar(history_section, orient=tk.VERTICAL, command=self.history_tree.yview)
        history_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.history_tree.configure(yscrollcommand=history_scrollbar.set)
    
    def create_settings_tab(self):
        self.settings_frame = tk.Frame(self.notebook, bg=self.bg_color)
        self.notebook.add(self.settings_frame, text="Settings")
        
        # Settings section
        settings_section = tk.LabelFrame(
            self.settings_frame,
            text="Application Settings",
            font=self.subtitle_font,
            bg=self.bg_color,
            fg=self.text_color,
            padx=10,
            pady=10
        )
        settings_section.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Database management
        db_management_frame = tk.Frame(settings_section, bg=self.bg_color)
        db_management_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(
            db_management_frame,
            text="Database Management:",
            font=("Helvetica", 12, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(anchor="w")
        
        button_frame = tk.Frame(db_management_frame, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=5)
        
        self.create_hover_button(
            button_frame,
            text="Clear All Data",
            command=self.clear_all_data,
            bg_color=self.highlight_color,
            hover_color="#c0392b",
            font=self.button_font,
            padx=15,
            pady=8
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.create_hover_button(
            button_frame,
            text="Reset Found Status",
            command=self.reset_found_status,
            bg_color=self.warning_color,
            hover_color="#e67e22",
            font=self.button_font,
            padx=15,
            pady=8
        ).pack(side=tk.LEFT)
        
        # About section
        about_section = tk.LabelFrame(
            self.settings_frame,
            text="About",
            font=self.subtitle_font,
            bg=self.bg_color,
            fg=self.text_color,
            padx=10,
            pady=10
        )
        about_section.pack(fill=tk.X, padx=10, pady=10)
        
        about_text = """
Library Stock Verification System
Version 2.0

Developed for Malnad College of Engineering
        """
        
        about_label = tk.Label(
            about_section,
            text=about_text,
            font=("Helvetica", 11),
            bg=self.bg_color,
            fg=self.text_color,
            justify=tk.LEFT
        )
        about_label.pack(anchor="w")
    
    def create_hover_button(self, parent, text, command, bg_color, hover_color, **kwargs):
        button_frame = tk.Frame(parent, bg=bg_color, relief="flat", bd=0)
        
        button = tk.Button(
            button_frame, 
            text=text, 
            command=command, 
            bg=bg_color, 
            fg=self.text_color,
            relief="flat",
            bd=0,
            activebackground=hover_color,
            activeforeground=self.text_color,
            cursor="hand2",
            **kwargs
        )
        
        button.config(
            font=kwargs.get('font', self.button_font),
            padx=kwargs.get('padx', 15),
            pady=kwargs.get('pady', 8)
        )
        
        def on_enter(e):
            button.config(bg=hover_color)
            button_frame.config(bg=hover_color)
            button_frame.config(relief="raised", bd=1)
        
        def on_leave(e):
            button.config(bg=bg_color)
            button_frame.config(bg=bg_color)
            button_frame.config(relief="flat", bd=0)
        
        def on_press(e):
            button.config(bg=bg_color)
            button_frame.config(bg=bg_color)
        
        def on_release(e):
            button.config(bg=hover_color)
            button_frame.config(bg=hover_color)
        
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
        button.bind("<Button-1>", on_press)
        button.bind("<ButtonRelease-1>", on_release)
        
        button.pack(fill="both", expand=True, padx=2, pady=2)
        
        return button_frame 

    # File browsing methods
    def browse_import_files(self):
        filepaths = filedialog.askopenfilenames(
            title="Select Excel files with current books",
            filetypes=(("Excel files", "*.xlsx *.xls"), ("All files", "*.*"))
        )
        for filepath in filepaths:
            if filepath not in self.import_files_listbox.get(0, tk.END):
                self.import_files_listbox.insert(tk.END, filepath)
    
    def browse_original_files(self):
        filepaths = filedialog.askopenfilenames(
            title="Select Excel files with original books",
            filetypes=(("Excel files", "*.xlsx *.xls"), ("All files", "*.*"))
        )
        for filepath in filepaths:
            if filepath not in self.original_files_listbox.get(0, tk.END):
                self.original_files_listbox.insert(tk.END, filepath)
    
    def remove_import_files(self):
        selected_indices = self.import_files_listbox.curselection()
        for index in reversed(selected_indices):
            self.import_files_listbox.delete(index)
    
    def remove_original_files(self):
        selected_indices = self.original_files_listbox.curselection()
        for index in reversed(selected_indices):
            self.original_files_listbox.delete(index)
    
    def clear_import_files(self):
        self.import_files_listbox.delete(0, tk.END)
        self.status_bar.config(text="Import files cleared")
    
    def clear_original_files(self):
        self.original_files_listbox.delete(0, tk.END)
        self.status_bar.config(text="Original files cleared")
    
    # Database operations
    def build_original_database(self):
        files = list(self.original_files_listbox.get(0, tk.END))
        
        if not files:
            messagebox.showerror("Error", "Please select Excel files with master inventory")
            return
        
        try:
            self.status_bar.config(text="Building master database...")
            self.root.config(cursor="watch")
            self.root.update()
            
            threading.Thread(target=self._build_original_database_thread, args=(files,), daemon=True).start()
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            self.status_bar.config(text="Ready")
            self.root.config(cursor="")
    
    def _build_original_database_thread(self, files):
        try:
            conn = self.get_db_connection()
            cursor = conn.cursor()
            
            # Clear existing books
            cursor.execute("DELETE FROM books")
            conn.commit()
            
            total_files = len(files)
            current_file = 0
            
            for file_path in files:
                current_file += 1
                progress = int((current_file / total_files) * 100)
                
                self.root.after(0, lambda p=progress: self.db_progress.config(value=p))
                self.root.after(0, lambda p=progress: self.db_progress_label.config(text=f"{p}%"))
                self.root.after(0, lambda f=file_path: self.db_status_label.config(text=f"Processing: {os.path.basename(f)}"))
                
                try:
                    excel_file = pd.ExcelFile(file_path, engine='openpyxl')
                    
                    for sheet_name in excel_file.sheet_names:
                        try:
                            sheet_df = pd.read_excel(file_path, sheet_name=sheet_name, engine='openpyxl')
                            if isinstance(sheet_df, pd.Series):
                                sheet_df = sheet_df.to_frame()
                                if sheet_df.columns[0] == 0:
                                    sheet_df.columns = ['Accn No']
                                else:
                                    sheet_df.columns = [sheet_df.name if sheet_df.name else 'Accn No']
                            elif not isinstance(sheet_df, pd.DataFrame):
                                continue
                            
                            # Find accession number column (primary requirement)
                            accn_no_col = None
                            
                            for col in sheet_df.columns:
                                col_lower = str(col).lower().strip()
                                if 'acc' in col_lower or 'accession' in col_lower or 'no' in col_lower or 'accn' in col_lower:
                                    accn_no_col = col
                                    break
                            
                            # If no specific accession column found, use the first column
                            if not accn_no_col and len(sheet_df.columns) > 0:
                                accn_no_col = sheet_df.columns[0]
                            
                            # Optional: Find author and title columns if they exist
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
                            
                            # Process rows - only accession number is required
                            if accn_no_col:
                                for _, row in sheet_df.iterrows():
                                    accn_no = str(row[accn_no_col]).strip().upper()
                                    authors = str(row.get(author_col, 'N/A')) if author_col else 'N/A'
                                    title = str(row.get(title_col, 'N/A')) if title_col else 'N/A'
                                    if accn_no and accn_no != 'NAN' and accn_no != 'NONE':
                                        cursor.execute(
                                            'INSERT OR REPLACE INTO books ("Accn No", Authors, Title, found, import_source) VALUES (?, ?, ?, 0, ?)',
                                            (accn_no, authors, title, os.path.basename(file_path))
                                        )
                                
                        except Exception as sheet_error:
                            continue
                            
                except Exception as e:
                    self.root.after(0, lambda: messagebox.showwarning("Warning", f"Could not read file {file_path}: {str(e)}"))
            
            conn.commit()
            
            # Update database info
            cursor.execute("SELECT COUNT(*) FROM books")
            total_books = cursor.fetchone()[0]
            
            conn.close()
            
            self.root.after(0, lambda: self.db_info_label.config(text=f"Master database created successfully! Total items: {total_books}"))
            self.root.after(0, lambda: self.db_progress_label.config(text="100%"))
            self.root.after(0, lambda: self.db_status_label.config(text="Master database created successfully!"))
            self.root.after(0, lambda: self.status_bar.config(text=f"Master database built with {total_books} items"))
            
            messagebox.showinfo("Success", f"Master database created successfully!\nTotal items: {total_books}")
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"An error occurred: {str(e)}"))
            self.root.after(0, lambda: self.status_bar.config(text="Master database build failed"))
        
        finally:
            self.root.after(0, lambda: self.root.config(cursor=""))
    
    def import_current_books(self):
        files = list(self.import_files_listbox.get(0, tk.END))
        
        if not files:
            messagebox.showerror("Error", "Please select Excel files with current inventory")
            return
        
        # Check if original database exists
        conn = self.get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM books")
        total_books = cursor.fetchone()[0]
        conn.close()
        
        if total_books == 0:
            messagebox.showerror("Error", "Please build the master database first")
            return
        
        try:
            self.status_bar.config(text="Processing current inventory...")
            self.root.config(cursor="watch")
            self.root.update()
            
            threading.Thread(target=self._import_current_books_thread, args=(files,), daemon=True).start()
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            self.status_bar.config(text="Ready")
            self.root.config(cursor="")
    
    def _import_current_books_thread(self, files):
        try:
            conn = self.get_db_connection()
            cursor = conn.cursor()
            
            # Reset found status
            cursor.execute("UPDATE books SET found = 0")
            conn.commit()
            
            # Clear extra books table
            cursor.execute("DELETE FROM extra_books")
            conn.commit()
            
            total_files = len(files)
            current_file = 0
            total_imported = 0
            found_books = 0
            extra_books = 0
            
            # Get all original books
            cursor.execute('SELECT "Accn No" FROM books')
            original_books = {row[0] for row in cursor.fetchall()}
            
            for file_path in files:
                current_file += 1
                progress = int((current_file / total_files) * 100)
                
                self.root.after(0, lambda p=progress: self.import_progress.config(value=p))
                self.root.after(0, lambda p=progress: self.import_progress_label.config(text=f"{p}%"))
                self.root.after(0, lambda f=file_path: self.import_status_label.config(text=f"Processing: {os.path.basename(f)}"))
                
                try:
                    excel_file = pd.ExcelFile(file_path, engine='openpyxl')
                    
                    for sheet_name in excel_file.sheet_names:
                        try:
                            sheet_df = pd.read_excel(file_path, sheet_name=sheet_name, engine='openpyxl')
                            
                            
                            if isinstance(sheet_df, pd.Series):
                                sheet_df = sheet_df.to_frame()
                                if sheet_df.columns[0] == 0:
                                    sheet_df.columns = ['Accn No']
                                else:
                                    sheet_df.columns = [sheet_df.name if sheet_df.name else 'Accn No']
                            elif not isinstance(sheet_df, pd.DataFrame):
                                continue
                            
                            # Find accession number column (primary requirement)
                            accn_no_col = None
                            
                            for col in sheet_df.columns:
                                col_lower = str(col).lower().strip()
                                if 'acc' in col_lower or 'accession' in col_lower or 'no' in col_lower or 'accn' in col_lower:
                                    accn_no_col = col
                                    break
                            
                            # If no specific accession column found, use the first column
                            if not accn_no_col and len(sheet_df.columns) > 0:
                                accn_no_col = sheet_df.columns[0]
                            
                            # Optional: Find author and title columns if they exist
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
                            
                            # Process rows - only accession number is required
                            if accn_no_col:
                                for _, row in sheet_df.iterrows():
                                    accn_no = str(row[accn_no_col]).strip().upper()
                                    authors = str(row.get(author_col, 'N/A')) if author_col else 'N/A'
                                    title = str(row.get(title_col, 'N/A')) if title_col else 'N/A'
                                    
                                    if accn_no and accn_no != 'NAN' and accn_no != 'NONE':
                                        total_imported += 1
                                        
                                        if accn_no in original_books:
                                            # Book found in original database
                                            cursor.execute(
                                                'UPDATE books SET found = 1, last_updated = CURRENT_TIMESTAMP WHERE "Accn No" = ?',
                                                (accn_no,)
                                            )
                                            found_books += 1
                                        else:
                                            # Extra book
                                            cursor.execute(
                                                'INSERT INTO extra_books ("Accn No", Authors, Title, source_file) VALUES (?, ?, ?, ?)',
                                                (accn_no, authors, title, os.path.basename(file_path))
                                            )
                                            extra_books += 1
                                
                        except Exception as sheet_error:
                            continue
                            
                except Exception as e:
                    self.root.after(0, lambda: messagebox.showwarning("Warning", f"Could not read file {file_path}: {str(e)}"))
            
            conn.commit()
            
            # Calculate missing books
            cursor.execute("SELECT COUNT(*) FROM books WHERE found = 0")
            missing_books = cursor.fetchone()[0]
            
            # Record import history
            cursor.execute(
                "INSERT INTO import_history (source_file, total_books, found_books, missing_books, extra_books, status) VALUES (?, ?, ?, ?, ?, ?)",
                (f"{len(files)} files", total_imported, found_books, missing_books, extra_books, "Success")
            )
            conn.commit()
            conn.close()
            
            # Update statistics
            self.root.after(0, lambda: self.update_statistics())
            self.root.after(0, lambda: self.update_import_history())
            
            # Show results
            result_message = f"Verification completed successfully!\n\n"
            result_message += f"Total items processed: {total_imported}\n"
            result_message += f"Found in master database: {found_books}\n"
            result_message += f"Missing from master database: {missing_books}\n"
            result_message += f"Extra items (not in master): {extra_books}"
            
            self.root.after(0, lambda: messagebox.showinfo("Verification Complete", result_message))
            self.root.after(0, lambda: self.import_progress_label.config(text="100%"))
            self.root.after(0, lambda: self.import_status_label.config(text="Verification completed successfully!"))
            self.root.after(0, lambda: self.status_bar.config(text=f"Verification completed: {found_books} found, {missing_books} missing, {extra_books} extra"))
            
            # Switch to Reports tab after successful import
            self.root.after(1000, lambda: self.notebook.select(2))  # Switch to Reports tab (index 2)
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"An error occurred: {str(e)}"))
            self.root.after(0, lambda: self.status_bar.config(text="Verification failed"))
        
        finally:
            self.root.after(0, lambda: self.root.config(cursor=""))
    
    def update_statistics(self):
        conn = self.get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM books")
        total = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM books WHERE found = 1")
        found = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM books WHERE found = 0")
        missing = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM extra_books")
        extra = cursor.fetchone()[0]
        
        conn.close()
        
        self.stats_label.config(text=f"Total: {total} | Found: {found} | Missing: {missing} | Extra: {extra}")
    
    def update_import_history(self):
        conn = self.get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT import_date, source_file, total_books, found_books, missing_books, extra_books, status FROM import_history ORDER BY import_date DESC LIMIT 50")
        
        # Clear existing items
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        
        # Add new items
        for row in cursor.fetchall():
            date_str = row[0][:19] if row[0] else "Unknown"
            self.history_tree.insert("", "end", values=(
                date_str,
                row[1],
                row[2],
                row[3],
                row[4],
                row[5],
                row[6]
            ))
        
        conn.close()
    
    # Export methods
    def export_missing_books(self):
        try:
            conn = self.get_db_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT "Accn No", Authors, Title FROM books WHERE found = 0')
            missing_books = cursor.fetchall()
            conn.close()
            
            if not missing_books:
                messagebox.showinfo("Info", "No missing items to export")
                return
            
            filepath = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=(("Excel files", "*.xlsx"), ("All files", "*.*")),
                title="Save Missing Books Report",
                initialfile="missing_books_report.xlsx"
            )
            
            if not filepath:
                return
            
            df = pd.DataFrame(missing_books, columns=["Acc No", "Author Name", "Title"])
            
            writer = pd.ExcelWriter(filepath, engine='openpyxl')
            df.to_excel(writer, index=False, sheet_name='Missing Books')
            
            workbook = writer.book
            worksheet = writer.sheets['Missing Books']
            
            # Format header
            color_hex = self.missing_color.replace('#', '')
            argb_color = f"FF{color_hex}"
            
            header_fill = PatternFill(start_color=argb_color, end_color=argb_color, fill_type="solid")
            header_font = Font(color="FFFFFF", bold=True)
            
            for col_num, value in enumerate(df.columns.values):
                cell = worksheet.cell(row=1, column=col_num + 1)
                cell.fill = header_fill
                cell.font = header_font
            
            # Auto-adjust column widths
            for column in worksheet.columns:
                max_length = 0
                column = [cell for cell in column]
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(cell.value)
                    except:
                        pass
                adjusted_width = (max_length + 2) * 1.2
                worksheet.column_dimensions[get_column_letter(column[0].column)].width = adjusted_width
            
            worksheet.freeze_panes = "A2"
            workbook.save(filepath)
            writer.close()
            
            messagebox.showinfo("Success", f"Missing items exported to:\n{filepath}")
            self.status_bar.config(text=f"Exported {len(missing_books)} missing items")
            
            # Open file location after successful export
            self.open_file_location(filepath)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export: {str(e)}")
            self.status_bar.config(text="Export failed")
    
    def export_extra_books(self):
        try:
            conn = self.get_db_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT "Accn No", Authors, Title, source_file FROM extra_books')
            extra_books = cursor.fetchall()
            conn.close()
            
            if not extra_books:
                messagebox.showinfo("Info", "No extra items to export")
                return
            
            filepath = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=(("Excel files", "*.xlsx"), ("All files", "*.*")),
                title="Save Extra Books Report",
                initialfile="extra_books_report.xlsx"
            )
            
            if not filepath:
                return
            
            df = pd.DataFrame(extra_books, columns=["Acc No", "Author Name", "Title", "Source File"])
            
            writer = pd.ExcelWriter(filepath, engine='openpyxl')
            df.to_excel(writer, index=False, sheet_name='Extra Books')
            
            workbook = writer.book
            worksheet = writer.sheets['Extra Books']
            
            # Format header
            color_hex = self.warning_color.replace('#', '')
            argb_color = f"FF{color_hex}"
            
            header_fill = PatternFill(start_color=argb_color, end_color=argb_color, fill_type="solid")
            header_font = Font(color="FFFFFF", bold=True)
            
            for col_num, value in enumerate(df.columns.values):
                cell = worksheet.cell(row=1, column=col_num + 1)
                cell.fill = header_fill
                cell.font = header_font
            
            # Auto-adjust column widths
            for column in worksheet.columns:
                max_length = 0
                column = [cell for cell in column]
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(cell.value)
                    except:
                        pass
                adjusted_width = (max_length + 2) * 1.2
                worksheet.column_dimensions[get_column_letter(column[0].column)].width = adjusted_width
            
            worksheet.freeze_panes = "A2"
            workbook.save(filepath)
            writer.close()
            
            messagebox.showinfo("Success", f"Extra items exported to:\n{filepath}")
            self.status_bar.config(text=f"Exported {len(extra_books)} extra items")
            
            # Open file location after successful export
            self.open_file_location(filepath)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export: {str(e)}")
            self.status_bar.config(text="Export failed")
    
    def export_complete_report(self):
        try:
            conn = self.get_db_connection()
            cursor = conn.cursor()
            
            # Get all books with their status
            cursor.execute('SELECT "Accn No", Authors, Title, found FROM books ORDER BY "Accn No"')
            all_books = cursor.fetchall()
            
            if not all_books:
                messagebox.showinfo("Info", "No items in database to export")
                conn.close()
                return
            
            filepath = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=(("Excel files", "*.xlsx"), ("All files", "*.*")),
                title="Save Complete Report",
                initialfile="complete_library_report.xlsx"
            )
            
            if not filepath:
                conn.close()
                return
            
            # Create DataFrame
            df = pd.DataFrame(all_books, columns=["Accn No", "Author Name", "Title", "Found"])
            df["Status"] = df["Found"].map({1: "Found", 0: "Missing"})
            
            writer = pd.ExcelWriter(filepath, engine='openpyxl')
            
            # Main books sheet
            df.to_excel(writer, index=False, sheet_name='All Books')
            workbook = writer.book
            worksheet = writer.sheets['All Books']
            
            # Format header
            header_fill = PatternFill(start_color="FF2874A6", end_color="FF2874A6", fill_type="solid")
            header_font = Font(color="FFFFFF", bold=True)
            
            for col_num, value in enumerate(df.columns.values):
                cell = worksheet.cell(row=1, column=col_num + 1)
                cell.fill = header_fill
                cell.font = header_font
            
            # Color code found/missing
            found_fill = PatternFill(start_color="FF27AE60", end_color="FF27AE60", fill_type="solid")
            missing_fill = PatternFill(start_color="FFE74C3C", end_color="FFE74C3C", fill_type="solid")
            
            for row_num in range(2, len(df) + 2):
                found_status = worksheet.cell(row=row_num, column=5).value
                if found_status == "Found":
                    for col in range(1, 6):
                        worksheet.cell(row=row_num, column=col).fill = found_fill
                else:
                    for col in range(1, 6):
                        worksheet.cell(row=row_num, column=col).fill = missing_fill
            
            # Auto-adjust column widths
            for column in worksheet.columns:
                max_length = 0
                column = [cell for cell in column]
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(cell.value)
                    except:
                        pass
                adjusted_width = (max_length + 2) * 1.2
                worksheet.column_dimensions[get_column_letter(column[0].column)].width = adjusted_width
            
            worksheet.freeze_panes = "A2"
            
            # Summary sheet
            summary_data = []
            cursor.execute("SELECT COUNT(*) FROM books")
            total = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM books WHERE found = 1")
            found = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM books WHERE found = 0")
            missing = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM extra_books")
            extra = cursor.fetchone()[0]
            
            conn.close()
            
            summary_data.append(["Total Items", total])
            summary_data.append(["Found Items", found])
            summary_data.append(["Missing Items", missing])
            summary_data.append(["Extra Items", extra])
            summary_data.append(["Found Percentage", f"{(found/total*100):.2f}%" if total > 0 else "0%"])
            
            summary_df = pd.DataFrame(summary_data, columns=["Metric", "Count"])
            summary_df.to_excel(writer, index=False, sheet_name='Summary')
            
            summary_worksheet = writer.sheets['Summary']
            
            # Format summary header
            for col_num, value in enumerate(summary_df.columns.values):
                cell = summary_worksheet.cell(row=1, column=col_num + 1)
                cell.fill = header_fill
                cell.font = header_font
            
            # Auto-adjust summary column widths
            for column in summary_worksheet.columns:
                max_length = 0
                column = [cell for cell in column]
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(cell.value)
                    except:
                        pass
                adjusted_width = (max_length + 2) * 1.2
                summary_worksheet.column_dimensions[get_column_letter(column[0].column)].width = adjusted_width
            
            workbook.save(filepath)
            writer.close()
            
            messagebox.showinfo("Success", f"Complete verification report exported to:\n{filepath}")
            self.status_bar.config(text=f"Exported complete verification report with {len(all_books)} items")
            
            # Open file location after successful export
            self.open_file_location(filepath)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export: {str(e)}")
            self.status_bar.config(text="Export failed")
    
    # Settings methods
    def clear_all_data(self):
        if messagebox.askyesno("Confirm", "This will delete all data from the database. Are you sure?"):
            try:
                conn = self.get_db_connection()
                cursor = conn.cursor()
                cursor.execute("DELETE FROM books")
                cursor.execute("DELETE FROM extra_books")
                cursor.execute("DELETE FROM import_history")
                conn.commit()
                conn.close()
                
                self.update_statistics()
                self.update_import_history()
                self.db_info_label.config(text="Database not built yet")
                
                messagebox.showinfo("Success", "All data cleared successfully")
                self.status_bar.config(text="All data cleared")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to clear data: {str(e)}")
    
    def open_file_location(self, filepath):
        """Open the folder containing the exported file"""
        try:
            if platform.system() == "Windows":
                subprocess.run(["explorer", "/select,", filepath])
            elif platform.system() == "Darwin":  # macOS
                subprocess.run(["open", "-R", filepath])
            else:  # Linux
                subprocess.run(["xdg-open", os.path.dirname(filepath)])
        except Exception as e:
            print(f"Could not open file location: {e}")
    
    def reset_found_status(self):
        if messagebox.askyesno("Confirm", "This will reset all found status to 0. Are you sure?"):
            try:
                conn = self.get_db_connection()
                cursor = conn.cursor()
                cursor.execute("UPDATE books SET found = 0")
                conn.commit()
                conn.close()
                
                self.update_statistics()
                
                messagebox.showinfo("Success", "Found status reset successfully")
                self.status_bar.config(text="Found status reset")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to reset status: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("1400x900+100+100")
    root.lift()
    root.attributes('-topmost', True)
    root.after_idle(root.attributes, '-topmost', False)
    app = EnhancedLibraryStockApp(root)
    root.mainloop() 