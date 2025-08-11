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

class LibraryStockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Stock Check - Malnad College of Engineering")
        self.root.geometry("1200x800")
        self.root.configure(bg="#2c3e50")
        
        # Set window to maximize
        self.root.state('zoomed')
        
        # Set application icon
        self.set_application_icon()
        
        # Create database connections
        self.conn_a = sqlite3.connect('database_a.db')
        self.conn_b = sqlite3.connect('database_b.db')
        self.create_tables()
        
        # Logo and animation variables
        self.logo_img = None
        self.logo_frames = []
        self.current_frame = 0
        self.animation_running = False
        
        # Colors
        self.bg_color = "#2c3e50"
        self.header_color = "#1a5276"  # Darker blue for professional look
        self.button_color = "#2874a6"
        self.button_hover_color = "#3498db"  # Lighter blue for hover
        self.highlight_color = "#e74c3c"
        self.found_color = "#27ae60"  # Green for found items
        self.found_hover_color = "#2ecc71"  # Lighter green for hover
        self.missing_color = "#e74c3c"  # Red for missing items
        self.missing_hover_color = "#c0392b"  # Darker red for hover
        self.text_color = "#ffffff"
        
        # Fonts
        self.title_font = ("Helvetica", 28, "bold")
        self.subtitle_font = ("Helvetica", 16)
        self.button_font = ("Helvetica", 12, "bold")
        self.tree_font = ("Helvetica", 11)
        
        # Show splash screen
        self.show_splash()
    
    def set_application_icon(self):
        try:
            if getattr(sys, 'frozen', False):
                # Running as EXE
                application_path = sys._MEIPASS
            else:
                # Running as script
                application_path = os.path.dirname(os.path.abspath(__file__))
            
            icon_path = os.path.join(application_path, 'mce_logo.ico')
            self.root.iconbitmap(icon_path)
        except Exception as e:
            print(f"Could not load icon: {e}")
    
    def create_tables(self):
        # Database A - Main database with books info
        cursor_a = self.conn_a.cursor()
        cursor_a.execute('''
            CREATE TABLE IF NOT EXISTS books (
                acc_no TEXT PRIMARY KEY,
                author_name TEXT,
                title TEXT,
                found INTEGER DEFAULT 0
            )
        ''')
        self.conn_a.commit()
        
        # Database B - Reference database with only acc_no
        cursor_b = self.conn_b.cursor()
        cursor_b.execute('''
            CREATE TABLE IF NOT EXISTS reference_books (
                acc_no TEXT PRIMARY KEY
            )
        ''')
        self.conn_b.commit()
    
    def load_logo_image(self, size=(300, 300)):
        try:
            if getattr(sys, 'frozen', False):
                # Running as EXE
                application_path = sys._MEIPASS
            else:
                # Running as script
                application_path = os.path.dirname(os.path.abspath(__file__))
            
            logo_path = os.path.join(application_path, 'mce_logo.png')
            img = Image.open(logo_path)
            img = img.resize(size, Image.LANCZOS)
            return ImageTk.PhotoImage(img)
        except Exception as e:
            print(f"Error loading logo: {e}")
            # Create a default logo
            img = Image.new('RGB', size, color=self.header_color)
            draw = ImageDraw.Draw(img)
            font = ImageFont.truetype("arial.ttf", 40) if sys.platform == 'win32' else ImageFont.load_default()
            draw.text((50, 120), "MCE\nLibrary", fill="white", font=font)
            return ImageTk.PhotoImage(img)
    
    def create_animation_frames(self):
        try:
            if getattr(sys, 'frozen', False):
                # Running as EXE
                application_path = sys._MEIPASS
            else:
                # Running as script
                application_path = os.path.dirname(os.path.abspath(__file__))
            
            logo_path = os.path.join(application_path, 'mce_logo.png')
            base_img = Image.open(logo_path)
            
            # Create 10 animation frames with still logo and rotating loading circle
            for i in range(10):
                # Create background with still logo
                bg = Image.new('RGBA', (300, 300), self.bg_color)
                
                # Resize and paste the still logo
                logo_resized = base_img.resize((200, 200), Image.LANCZOS)
                offset = ((300 - 200) // 2, (300 - 200) // 2 - 30)
                bg.paste(logo_resized, offset)
                
                # Create rotating loading circle
                circle_center = (150, 250)
                radius = 20
                angle = i * 36  # 0 to 360 degrees
                
                # Draw rotating arc
                draw = ImageDraw.Draw(bg)
                start_angle = angle
                end_angle = angle + 270  # 3/4 circle
                
                # Convert angles to coordinates
                start_x = circle_center[0] + radius * math.cos(math.radians(start_angle))
                start_y = circle_center[1] + radius * math.sin(math.radians(start_angle))
                end_x = circle_center[0] + radius * math.cos(math.radians(end_angle))
                end_y = circle_center[1] + radius * math.sin(math.radians(end_angle))
                
                # Draw the arc
                bbox = (circle_center[0] - radius, circle_center[1] - radius,
                       circle_center[0] + radius, circle_center[1] + radius)
                draw.arc(bbox, start=start_angle, end=end_angle, fill="white", width=3)
                
                self.logo_frames.append(ImageTk.PhotoImage(bg))
        except Exception as e:
            print(f"Error creating animation frames: {e}")
            # Create a single default frame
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
        
        # Create animation frames
        self.create_animation_frames()
        
        # Logo animation
        self.logo_label = tk.Label(self.splash, image=self.logo_frames[0], bg=self.bg_color)
        self.logo_label.pack(pady=20)
        
        # College name with smaller font and better spacing
        self.college_label = tk.Label(
            self.splash, 
            text="Malnad College of Engineering", 
            font=("Helvetica", 28, "bold"), 
            fg=self.text_color, 
            bg=self.bg_color,
            wraplength=650  # Allow text to wrap if needed
        )
        self.college_label.pack(pady=10)
        
        # System name
        self.system_label = tk.Label(
            self.splash, 
            text="Library Stock Check", 
            font=("Helvetica", 16), 
            fg=self.text_color, 
            bg=self.bg_color
        )
        self.system_label.pack(pady=8)
        
        # Loading progress
        self.progress = ttk.Progressbar(
            self.splash, 
            orient="horizontal", 
            length=500, 
            mode="determinate"
        )
        self.progress.pack(pady=30)
        
        # Start animation
        self.animate_logo()
        
        # Simulate loading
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
        # Main frame
        self.main_frame = tk.Frame(self.root, bg=self.bg_color)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header with college logo and name
        self.create_header()
        
        # Body
        self.body_frame = tk.Frame(self.main_frame, bg=self.bg_color)
        self.body_frame.pack(fill=tk.BOTH, expand=True)
        
        # Main panel - Input and Progress
        self.main_panel = tk.Frame(self.body_frame, bg=self.bg_color)
        self.main_panel.pack(fill=tk.BOTH, expand=True, padx=10)
        
        # Input Section
        self.create_input_section()
        
        # Progress Section
        self.create_progress_section()
        
        # Status bar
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
        
        # Load logo for header
        self.logo_img = self.load_logo_image(size=(80, 80))
        
        # Logo in header
        self.logo_header = tk.Label(
            self.header_frame, 
            image=self.logo_img, 
            bg=self.header_color
        )
        self.logo_header.pack(side=tk.LEFT, padx=20)
        
        # System title only
        title_frame = tk.Frame(self.header_frame, bg=self.header_color)
        title_frame.pack(side=tk.LEFT, fill=tk.Y, expand=True)
        
        self.system_title = tk.Label(
            title_frame, 
            text="Library Stock Check", 
            font=("Helvetica", 24, "bold"), 
            fg=self.text_color, 
            bg=self.header_color
        )
        self.system_title.pack(anchor="center", pady=20)
    
    def create_input_section(self):
        input_frame = tk.LabelFrame(
            self.main_panel, 
            text="Database Management", 
            font=self.subtitle_font, 
            bg=self.bg_color, 
            fg=self.text_color,
            padx=10,
            pady=10
        )
        input_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Database A Files (6 Excel sheets)
        tk.Label(
            input_frame, 
            text="Database A Excel Files (6 sheets):", 
            font=("Helvetica", 12), 
            bg=self.bg_color, 
            fg=self.text_color
        ).grid(row=0, column=0, sticky="w", pady=(0, 5))
        
        # Create a frame for the listbox and scrollbar
        db_a_files_frame = tk.Frame(input_frame, bg=self.bg_color)
        db_a_files_frame.grid(row=1, column=0, padx=(0, 10), sticky="ew")
        
        self.db_a_files_listbox = tk.Listbox(
            db_a_files_frame,
            height=4,
            font=("Helvetica", 10),
            selectmode=tk.EXTENDED,
            bg="#ffffff",
            fg="#2c3e50",
            selectbackground=self.button_color,
            selectforeground="white",
            relief="flat",
            bd=1,
            highlightthickness=1,
            highlightcolor=self.button_color
        )
        self.db_a_files_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        db_a_scrollbar = tk.Scrollbar(db_a_files_frame, orient=tk.VERTICAL)
        db_a_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.db_a_files_listbox.config(yscrollcommand=db_a_scrollbar.set)
        db_a_scrollbar.config(command=self.db_a_files_listbox.yview)
        
        db_a_buttons_frame = tk.Frame(input_frame, bg=self.bg_color)
        db_a_buttons_frame.grid(row=1, column=1, sticky="e")
        
        self.create_hover_button(
            db_a_buttons_frame, 
            text="Add Files", 
            command=self.browse_db_a_files, 
            bg_color=self.button_color,
            hover_color=self.button_hover_color,
            font=self.button_font,
            padx=10
        ).pack(pady=2)
        
        self.create_hover_button(
            db_a_buttons_frame, 
            text="Remove", 
            command=self.remove_db_a_files, 
            bg_color=self.missing_color,
            hover_color=self.missing_hover_color,
            font=self.button_font,
            padx=10
        ).pack(pady=2)
        
        # Database B Files (60 Excel sheets)
        tk.Label(
            input_frame, 
            text="Database B Excel Files (60 sheets):", 
            font=("Helvetica", 12), 
            bg=self.bg_color, 
            fg=self.text_color
        ).grid(row=2, column=0, sticky="w", pady=(10, 5))
        
        # Create a frame for the listbox and scrollbar
        db_b_files_frame = tk.Frame(input_frame, bg=self.bg_color)
        db_b_files_frame.grid(row=3, column=0, padx=(0, 10), sticky="ew")
        
        self.db_b_files_listbox = tk.Listbox(
            db_b_files_frame,
            height=4,
            font=("Helvetica", 10),
            selectmode=tk.EXTENDED,
            bg="#ffffff",
            fg="#2c3e50",
            selectbackground=self.button_color,
            selectforeground="white",
            relief="flat",
            bd=1,
            highlightthickness=1,
            highlightcolor=self.button_color
        )
        self.db_b_files_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        db_b_scrollbar = tk.Scrollbar(db_b_files_frame, orient=tk.VERTICAL)
        db_b_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.db_b_files_listbox.config(yscrollcommand=db_b_scrollbar.set)
        db_b_scrollbar.config(command=self.db_b_files_listbox.yview)
        
        db_b_buttons_frame = tk.Frame(input_frame, bg=self.bg_color)
        db_b_buttons_frame.grid(row=3, column=1, sticky="e")
        
        self.create_hover_button(
            db_b_buttons_frame, 
            text="Add Files", 
            command=self.browse_db_b_files, 
            bg_color=self.button_color,
            hover_color=self.button_hover_color,
            font=self.button_font,
            padx=10
        ).pack(pady=2)
        
        self.create_hover_button(
            db_b_buttons_frame, 
            text="Remove", 
            command=self.remove_db_b_files, 
            bg_color=self.missing_color,
            hover_color=self.missing_hover_color,
            font=self.button_font,
            padx=10
        ).pack(pady=2)
        
        # Buttons frame
        buttons_frame = tk.Frame(input_frame, bg=self.bg_color)
        buttons_frame.grid(row=4, column=0, columnspan=2, pady=20, sticky="ew")
        
        # Clear All Button
        clear_all_btn = self.create_hover_button(
            buttons_frame, 
            text="CLEAR ALL", 
            command=self.clear_all_files, 
            bg_color=self.highlight_color,
            hover_color="#c0392b",
            font=("Helvetica", 12, "bold"),
            padx=20,
            pady=10
        )
        clear_all_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Process Button
        process_btn = self.create_hover_button(
            buttons_frame, 
            text="PROCESS DATABASES", 
            command=self.process_databases, 
            bg_color=self.found_color,
            hover_color=self.found_hover_color,
            font=("Helvetica", 14, "bold"),
            padx=25,
            pady=12
        )
        process_btn.pack(side=tk.RIGHT, fill=tk.X, expand=True)
        
        # Configure grid weights
        input_frame.grid_columnconfigure(0, weight=1)
    
    def create_hover_button(self, parent, text, command, bg_color, hover_color, **kwargs):
        """Create a button with hover effects and rounded corners"""
        # Create a custom button frame for rounded corners
        button_frame = tk.Frame(parent, bg=bg_color, relief="flat", bd=0)
        
        # Create the actual button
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
        
        # Apply rounded corners using a custom style
        button.config(
            font=kwargs.get('font', self.button_font),
            padx=kwargs.get('padx', 15),
            pady=kwargs.get('pady', 8)
        )
        
        def on_enter(e):
            button.config(bg=hover_color)
            button_frame.config(bg=hover_color)
            # Add subtle shadow effect
            button_frame.config(relief="raised", bd=1)
        
        def on_leave(e):
            button.config(bg=bg_color)
            button_frame.config(bg=bg_color)
            # Remove shadow effect
            button_frame.config(relief="flat", bd=0)
        
        def on_press(e):
            button.config(bg=bg_color)
            button_frame.config(bg=bg_color)
        
        def on_release(e):
            button.config(bg=hover_color)
            button_frame.config(bg=hover_color)
        
        # Bind events
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
        button.bind("<Button-1>", on_press)
        button.bind("<ButtonRelease-1>", on_release)
        
        # Pack the button inside the frame
        button.pack(fill="both", expand=True, padx=2, pady=2)
        
        return button_frame
    
    def create_rounded_button(self, parent, text, command, bg_color, hover_color, radius=10, **kwargs):
        """Create a button with true rounded corners using canvas"""
        # Create canvas for rounded button
        canvas = tk.Canvas(
            parent, 
            width=kwargs.get('width', 120), 
            height=kwargs.get('height', 40),
            bg=parent.cget('bg'),
            highlightthickness=0,
            relief="flat"
        )
        
        # Draw rounded rectangle
        def draw_rounded_rect(color):
            canvas.delete("all")
            # Draw rounded rectangle using our helper method
            self.create_rounded_rectangle(
                canvas, 2, 2, canvas.winfo_reqwidth()-2, canvas.winfo_reqheight()-2,
                radius=radius, fill=color, outline=color
            )
            # Add text
            canvas.create_text(
                canvas.winfo_reqwidth()//2, canvas.winfo_reqheight()//2,
                text=text, fill=self.text_color, font=kwargs.get('font', self.button_font)
            )
        
        # Initial draw
        draw_rounded_rect(bg_color)
        
        def on_enter(e):
            draw_rounded_rect(hover_color)
            canvas.config(cursor="hand2")
        
        def on_leave(e):
            draw_rounded_rect(bg_color)
            canvas.config(cursor="")
        
        def on_click(e):
            command()
        
        # Bind events
        canvas.bind("<Enter>", on_enter)
        canvas.bind("<Leave>", on_leave)
        canvas.bind("<Button-1>", on_click)
        
        return canvas
    
    def create_rounded_rectangle(self, canvas, x1, y1, x2, y2, radius=10, **kwargs):
        """Helper method to create rounded rectangle on canvas"""
        # Create rounded rectangle using arcs and lines
        points = [
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1
        ]
        
        # Draw the rounded rectangle
        canvas.create_polygon(points, smooth=True, **kwargs)
        
        # Draw the corner arcs
        canvas.create_arc(x1, y1, x1 + 2*radius, y1 + 2*radius, 
                         start=90, extent=90, **kwargs)
        canvas.create_arc(x2 - 2*radius, y1, x2, y1 + 2*radius, 
                         start=0, extent=90, **kwargs)
        canvas.create_arc(x2 - 2*radius, y2 - 2*radius, x2, y2, 
                         start=270, extent=90, **kwargs)
        canvas.create_arc(x1, y2 - 2*radius, x1 + 2*radius, y2, 
                         start=180, extent=90, **kwargs)
    
    def create_progress_section(self):
        progress_frame = tk.LabelFrame(
            self.main_panel, 
            text="Processing Progress", 
            font=self.subtitle_font, 
            bg=self.bg_color, 
            fg=self.text_color,
            padx=10,
            pady=10
        )
        progress_frame.pack(fill=tk.X, pady=10)
        
        # Progress bar
        self.progress_bar = ttk.Progressbar(
            progress_frame,
            orient="horizontal",
            length=800,
            mode="determinate",
            style="Custom.Horizontal.TProgressbar"
        )
        self.progress_bar.pack(fill=tk.X, pady=(10, 5))
        
        # Progress percentage label
        self.progress_label = tk.Label(
            progress_frame,
            text="0%",
            font=("Helvetica", 14, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.progress_label.pack(pady=(0, 10))
        
        # Status text label
        self.status_text_label = tk.Label(
            progress_frame,
            text="Ready to process",
            font=("Helvetica", 12),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.status_text_label.pack(pady=(0, 10))
        
        # Buttons frame
        buttons_frame = tk.Frame(progress_frame, bg=self.bg_color)
        buttons_frame.pack(fill=tk.X, pady=10)
        
        # Export Button
        export_btn = self.create_hover_button(
            buttons_frame, 
            text="EXPORT MISSING BOOKS", 
            command=self.export_missing_books, 
            bg_color=self.missing_color,
            hover_color=self.missing_hover_color,
            font=self.button_font,
            padx=20,
            pady=10
        )
        export_btn.pack(side=tk.LEFT, padx=(0, 10))
        

        
        # Stats Label with modern styling
        self.stats_label = tk.Label(
            buttons_frame, 
            text="Total: 0 | Found: 0 | Missing: 0", 
            font=("Helvetica", 12, "bold"), 
            bg=self.bg_color, 
            fg=self.text_color,
            pady=5
        )
        self.stats_label.pack(side=tk.RIGHT)
        
        # Configure custom progress bar style
        style = ttk.Style()
        style.configure("Custom.Horizontal.TProgressbar",
                       troughcolor=self.bg_color,
                       background=self.found_color,
                       bordercolor=self.button_color,
                       lightcolor=self.found_color,
                       darkcolor=self.found_color)
    
    def browse_db_a_files(self):
        filepaths = filedialog.askopenfilenames(
            title="Select Database A Excel Files",
            filetypes=(("Excel files", "*.xlsx *.xls"), ("All files", "*.*"))
        )
        for filepath in filepaths:
            if filepath not in self.db_a_files_listbox.get(0, tk.END):
                self.db_a_files_listbox.insert(tk.END, filepath)
    
    def browse_db_b_files(self):
        filepaths = filedialog.askopenfilenames(
            title="Select Database B Excel Files",
            filetypes=(("Excel files", "*.xlsx *.xls"), ("All files", "*.*"))
        )
        for filepath in filepaths:
            if filepath not in self.db_b_files_listbox.get(0, tk.END):
                self.db_b_files_listbox.insert(tk.END, filepath)
    
    def remove_db_a_files(self):
        selected_indices = self.db_a_files_listbox.curselection()
        for index in reversed(selected_indices):
            self.db_a_files_listbox.delete(index)
    
    def remove_db_b_files(self):
        selected_indices = self.db_b_files_listbox.curselection()
        for index in reversed(selected_indices):
            self.db_b_files_listbox.delete(index)
    
    def clear_all_files(self):
        """Clear all files from both Database A and Database B listboxes"""
        self.db_a_files_listbox.delete(0, tk.END)
        self.db_b_files_listbox.delete(0, tk.END)
        self.status_bar.config(text="All files cleared")
    
    def process_databases(self):
        db_a_files = list(self.db_a_files_listbox.get(0, tk.END))
        db_b_files = list(self.db_b_files_listbox.get(0, tk.END))
        
        if not db_a_files or not db_b_files:
            messagebox.showerror("Error", "Please select files for both Database A and Database B")
            return
        
        try:
            # Show processing animation
            self.status_bar.config(text="Processing databases...")
            self.root.config(cursor="watch")
            self.root.update()
            
            # Process databases in a separate thread
            threading.Thread(target=self._process_databases_thread, args=(db_a_files, db_b_files), daemon=True).start()
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            self.status_bar.config(text="Ready")
            self.root.config(cursor="")
    
    def _process_databases_thread(self, db_a_files, db_b_files):
        try:
            # Create new database connections for this thread
            thread_conn_a = sqlite3.connect('database_a.db')
            thread_conn_b = sqlite3.connect('database_b.db')
            
            # Clear existing data
            cursor_a = thread_conn_a.cursor()
            cursor_b = thread_conn_b.cursor()
            cursor_a.execute("DELETE FROM books")
            cursor_b.execute("DELETE FROM reference_books")
            thread_conn_a.commit()
            thread_conn_b.commit()
            
            # Calculate total steps for progress
            total_files = len(db_a_files) + len(db_b_files)
            current_step = 0
            
            # Initialize progress bar
            self.root.after(0, lambda: self.progress_bar.config(maximum=total_files))
            self.root.after(0, lambda: self.progress_bar.config(value=0))
            self.root.after(0, lambda: self.progress_label.config(text="0%"))
            self.root.after(0, lambda: self.status_text_label.config(text="Starting processing..."))
            
            # Process Database A files (6 Excel sheets)
            self.root.after(0, lambda: self.status_bar.config(text="Processing Database A files..."))
            
            for db_a_file in db_a_files:
                try:
                    # Update progress
                    current_step += 1
                    progress_percent = int((current_step / total_files) * 100)
                    self.root.after(0, lambda p=progress_percent: self.progress_bar.config(value=current_step))
                    self.root.after(0, lambda p=progress_percent: self.progress_label.config(text=f"{p}%"))
                    self.root.after(0, lambda f=db_a_file: self.status_text_label.config(text=f"Processing: {os.path.basename(f)}"))
                    
                    excel_file = pd.ExcelFile(db_a_file, engine='openpyxl')
                    
                    for sheet_name in excel_file.sheet_names:
                        try:
                            sheet_df = pd.read_excel(db_a_file, sheet_name=sheet_name, engine='openpyxl')
                            
                            # Robust type checking and conversion
                            if isinstance(sheet_df, pd.Series):
                                sheet_df = sheet_df.to_frame()
                                if sheet_df.columns[0] == 0:
                                    sheet_df.columns = ['acc_no']
                                else:
                                    sheet_df.columns = [sheet_df.name if sheet_df.name else 'acc_no']
                            elif not isinstance(sheet_df, pd.DataFrame):
                                continue
                            
                            # Check for required columns - try different possible column names
                            acc_no_col = None
                            author_col = None
                            title_col = None
                            
                            # Find accession number column
                            for col in sheet_df.columns:
                                col_lower = str(col).lower().strip()
                                if 'acc' in col_lower or 'accession' in col_lower or 'no' in col_lower:
                                    acc_no_col = col
                                    break
                            
                            # Find author column
                            for col in sheet_df.columns:
                                col_lower = str(col).lower().strip()
                                if 'author' in col_lower or 'name' in col_lower:
                                    author_col = col
                                    break
                            
                            # Find title column
                            for col in sheet_df.columns:
                                col_lower = str(col).lower().strip()
                                if 'title' in col_lower or 'book' in col_lower:
                                    title_col = col
                                    break
                            
                            if acc_no_col:
                                # Process each row
                                for _, row in sheet_df.iterrows():
                                    acc_no = str(row[acc_no_col]).strip().upper()
                                    author_name = str(row.get(author_col, 'N/A')) if author_col else 'N/A'
                                    title = str(row.get(title_col, 'N/A')) if title_col else 'N/A'
                                    
                                    if acc_no and acc_no != 'NAN' and acc_no != 'NONE' and acc_no != 'NAN':
                                        cursor_a.execute(
                                            "INSERT OR REPLACE INTO books (acc_no, author_name, title, found) VALUES (?, ?, ?, 0)",
                                            (acc_no, author_name, title)
                                        )
                            else:
                                # Try to use first column as acc_no if no specific column found
                                first_col = sheet_df.columns[0]
                                for _, row in sheet_df.iterrows():
                                    acc_no = str(row[first_col]).strip().upper()
                                    author_name = 'N/A'
                                    title = 'N/A'
                                    
                                    if acc_no and acc_no != 'NAN' and acc_no != 'NONE' and acc_no != 'NAN':
                                        cursor_a.execute(
                                            "INSERT OR REPLACE INTO books (acc_no, author_name, title, found) VALUES (?, ?, ?, 0)",
                                            (acc_no, author_name, title)
                                        )
                                
                        except Exception as sheet_error:
                            continue
                except Exception as e:
                    error_msg = str(e)
                    self.root.after(0, lambda: messagebox.showwarning("Warning", f"Could not read file {db_a_file}: {error_msg}"))
            
            thread_conn_a.commit()
            

            
            # Process Database B files (60 Excel sheets)
            self.root.after(0, lambda: self.status_bar.config(text="Processing Database B files..."))
            
            for db_b_file in db_b_files:
                try:
                    # Update progress
                    current_step += 1
                    progress_percent = int((current_step / total_files) * 100)
                    self.root.after(0, lambda p=progress_percent: self.progress_bar.config(value=current_step))
                    self.root.after(0, lambda p=progress_percent: self.progress_label.config(text=f"{p}%"))
                    self.root.after(0, lambda f=db_b_file: self.status_text_label.config(text=f"Processing: {os.path.basename(f)}"))
                    
                    excel_file = pd.ExcelFile(db_b_file, engine='openpyxl')
                    
                    for sheet_name in excel_file.sheet_names:
                        try:
                            sheet_df = pd.read_excel(db_b_file, sheet_name=sheet_name, engine='openpyxl')
                            
                            # Robust type checking and conversion
                            if isinstance(sheet_df, pd.Series):
                                sheet_df = sheet_df.to_frame()
                                if sheet_df.columns[0] == 0:
                                    sheet_df.columns = ['acc_no']
                                else:
                                    sheet_df.columns = [sheet_df.name if sheet_df.name else 'acc_no']
                            elif not isinstance(sheet_df, pd.DataFrame):
                                continue
                            
                            # Check for required column - try different possible column names
                            acc_no_col = None
                            
                            # Find accession number column
                            for col in sheet_df.columns:
                                col_lower = str(col).lower().strip()
                                if 'acc' in col_lower or 'accession' in col_lower or 'no' in col_lower:
                                    acc_no_col = col
                                    break
                            
                            if acc_no_col:
                                # Process each row
                                for _, row in sheet_df.iterrows():
                                    acc_no = str(row[acc_no_col]).strip().upper()
                                    
                                    if acc_no and acc_no != 'NAN' and acc_no != 'NONE' and acc_no != 'NAN':
                                        cursor_b.execute(
                                            "INSERT OR REPLACE INTO reference_books (acc_no) VALUES (?)",
                                            (acc_no,)
                                        )
                            else:
                                # Try to use first column as acc_no if no specific column found
                                first_col = sheet_df.columns[0]
                                for _, row in sheet_df.iterrows():
                                    acc_no = str(row[first_col]).strip().upper()
                                    
                                    if acc_no and acc_no != 'NAN' and acc_no != 'NONE' and acc_no != 'NAN':
                                        cursor_b.execute(
                                            "INSERT OR REPLACE INTO reference_books (acc_no) VALUES (?)",
                                            (acc_no,)
                                        )
                                
                        except Exception as sheet_error:
                            continue
                except Exception as e:
                    error_msg = str(e)
                    self.root.after(0, lambda: messagebox.showwarning("Warning", f"Could not read file {db_b_file}: {error_msg}"))
            
            thread_conn_b.commit()
            

            
            # Compare databases and update found status
            self.root.after(0, lambda: self.status_text_label.config(text="Comparing databases..."))
            self.root.after(0, lambda: self.status_bar.config(text="Comparing databases..."))
            
            # Get all reference acc_nos from Database B
            cursor_b.execute("SELECT acc_no FROM reference_books")
            reference_acc_nos = {row[0] for row in cursor_b.fetchall()}
            
            # Update found status in Database A
            cursor_a.execute("SELECT acc_no, author_name, title, found FROM books")
            books = cursor_a.fetchall()
            
            # Status update
            self.root.after(0, lambda: self.status_bar.config(text=f"Found {len(books)} books in Database A and {len(reference_acc_nos)} reference books in Database B"))
            

            
            total = 0
            found = 0
            missing = 0
            
            for book in books:
                acc_no, author_name, title, current_found = book
                
                # Check if book exists in reference database
                book_found = 1 if acc_no in reference_acc_nos else 0
                
                # Update found status
                cursor_a.execute(
                    "UPDATE books SET found = ? WHERE acc_no = ?",
                    (book_found, acc_no)
                )
                
                if book_found:
                    found += 1
                else:
                    missing += 1
                total += 1
                

            
            thread_conn_a.commit()
            thread_conn_a.close()
            thread_conn_b.close()
            
            # Update stats
            self.root.after(0, self._update_stats, (total, found, missing))
            self.root.after(0, lambda: self.progress_label.config(text="100%"))
            self.root.after(0, lambda: self.progress_bar.config(value=total_files))
            self.root.after(0, lambda: self.status_text_label.config(text="Processing completed successfully!"))
            self.root.after(0, lambda: self.status_bar.config(text="Processing completed"))
            
        except Exception as e:
            error_msg = str(e)
            self.root.after(0, lambda: messagebox.showerror("Error", f"An error occurred: {error_msg}"))
            self.root.after(0, lambda: self.status_bar.config(text="Processing failed"))
        
        finally:
            self.root.after(0, lambda: self.root.config(cursor=""))
            self.root.after(0, lambda: self.status_bar.config(text="Ready"))
    
    
    
    def _update_stats(self, stats):
        total, found, missing = stats
        self.stats_label.config(
            text=f"Total: {total} | Found: {found} | Missing: {missing}"
        )
    

    
    def export_missing_books(self):
        try:
            # Get missing books from database A
            cursor_a = self.conn_a.cursor()
            cursor_a.execute("SELECT acc_no, author_name, title FROM books WHERE found = 0")
            missing_books = cursor_a.fetchall()
            
            if not missing_books:
                messagebox.showinfo("Info", "No missing books to export")
                return
            
            # Show count of missing books in status bar
            self.status_bar.config(text=f"Found {len(missing_books)} missing books to export")
            
            # Ask for save location
            filepath = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=(("Excel files", "*.xlsx"), ("All files", "*.*")),
                title="Save Missing Books Report",
                initialfile="missing_books_report.xlsx"
            )
            
            if not filepath:
                return
            
            # Create DataFrame
            df = pd.DataFrame(missing_books, columns=["Acc No", "Author Name", "Title"])
            
            # Save to Excel with formatting
            writer = pd.ExcelWriter(filepath, engine='openpyxl')
            df.to_excel(writer, index=False, sheet_name='Missing Books')
            
            # Get workbook and worksheet
            workbook = writer.book
            worksheet = writer.sheets['Missing Books']
            
            # Format header - Convert hex color to aRGB format
            # Remove # if present and add FF for full opacity
            color_hex = self.missing_color.replace('#', '')
            argb_color = f"FF{color_hex}"  # FF = 100% opacity
            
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
            
            # Freeze header row
            worksheet.freeze_panes = "A2"
            
            # Save the workbook
            workbook.save(filepath)
            writer.close()
            
            messagebox.showinfo("Success", f"Missing books exported to:\n{filepath}")
            self.status_bar.config(text=f"Exported missing books to {filepath}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export: {str(e)}")
            self.status_bar.config(text="Export failed")

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("1200x800+100+100")  # Set size and position
    root.lift()  # Bring window to front
    root.attributes('-topmost', True)  # Make sure it appears on top
    root.after_idle(root.attributes, '-topmost', False)  # Then release topmost
    app = LibraryStockApp(root)
    root.mainloop()