#!/usr/bin/env python3
"""
M4A to MP3 Converter - GUI Version
A simple GUI application for converting M4A files to MP3 using tkinter.
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading
from pathlib import Path
from pydub import AudioSegment
import os


class M4AToMP3GUI:
    """GUI application for M4A to MP3 conversion."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("M4A to MP3 Converter")
        self.root.geometry("600x400")
        self.root.resizable(True, True)
        
        # Variables
        self.input_files = []
        self.output_directory = tk.StringVar()
        self.quality = tk.StringVar(value="192k")
        self.progress_var = tk.DoubleVar()
        self.status_var = tk.StringVar(value="Ready")
        
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the user interface."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(
            main_frame, 
            text="M4A to MP3 Converter", 
            font=("Arial", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Input files section
        ttk.Label(main_frame, text="Input Files:").grid(row=1, column=0, sticky=tk.W, pady=5)
        
        # File list
        self.file_listbox = tk.Listbox(main_frame, height=6)
        self.file_listbox.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Scrollbar for listbox
        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.file_listbox.yview)
        scrollbar.grid(row=2, column=2, sticky=(tk.N, tk.S), pady=5)
        self.file_listbox.configure(yscrollcommand=scrollbar.set)
        
        # File buttons
        file_buttons_frame = ttk.Frame(main_frame)
        file_buttons_frame.grid(row=3, column=0, columnspan=3, pady=5)
        
        ttk.Button(
            file_buttons_frame, 
            text="Add Files", 
            command=self.add_files
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            file_buttons_frame, 
            text="Add Directory", 
            command=self.add_directory
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            file_buttons_frame, 
            text="Clear List", 
            command=self.clear_files
        ).pack(side=tk.LEFT, padx=5)
        
        # Output directory section
        ttk.Label(main_frame, text="Output Directory:").grid(row=4, column=0, sticky=tk.W, pady=(20, 5))
        
        output_frame = ttk.Frame(main_frame)
        output_frame.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        output_frame.columnconfigure(0, weight=1)
        
        self.output_entry = ttk.Entry(output_frame, textvariable=self.output_directory)
        self.output_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        ttk.Button(
            output_frame, 
            text="Browse", 
            command=self.browse_output_directory
        ).grid(row=0, column=1)
        
        # Quality selection
        ttk.Label(main_frame, text="Quality:").grid(row=6, column=0, sticky=tk.W, pady=(20, 5))
        
        quality_frame = ttk.Frame(main_frame)
        quality_frame.grid(row=7, column=0, columnspan=3, sticky=tk.W, pady=5)
        
        qualities = ["128k", "192k", "256k", "320k"]
        for quality in qualities:
            ttk.Radiobutton(
                quality_frame, 
                text=quality, 
                variable=self.quality, 
                value=quality
            ).pack(side=tk.LEFT, padx=10)
        
        # Progress bar
        ttk.Label(main_frame, text="Progress:").grid(row=8, column=0, sticky=tk.W, pady=(20, 5))
        
        self.progress_bar = ttk.Progressbar(
            main_frame, 
            variable=self.progress_var, 
            maximum=100
        )
        self.progress_bar.grid(row=9, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        
        # Status label
        self.status_label = ttk.Label(main_frame, textvariable=self.status_var)
        self.status_label.grid(row=10, column=0, columnspan=3, pady=5)
        
        # Convert button
        self.convert_button = ttk.Button(
            main_frame, 
            text="Convert Files", 
            command=self.start_conversion,
            style="Accent.TButton"
        )
        self.convert_button.grid(row=11, column=0, columnspan=3, pady=(20, 0))
    
    def add_files(self):
        """Add individual M4A files to the conversion list."""
        files = filedialog.askopenfilenames(
            title="Select M4A Files",
            filetypes=[("M4A files", "*.m4a"), ("All files", "*.*")]
        )
        
        for file in files:
            if file not in self.input_files:
                self.input_files.append(file)
                self.file_listbox.insert(tk.END, Path(file).name)
    
    def add_directory(self):
        """Add all M4A files from a directory to the conversion list."""
        directory = filedialog.askdirectory(title="Select Directory with M4A Files")
        
        if directory:
            directory_path = Path(directory)
            m4a_files = list(directory_path.glob("*.m4a")) + list(directory_path.glob("*.M4A"))
            
            added_count = 0
            for file in m4a_files:
                file_str = str(file)
                if file_str not in self.input_files:
                    self.input_files.append(file_str)
                    self.file_listbox.insert(tk.END, file.name)
                    added_count += 1
            
            if added_count > 0:
                messagebox.showinfo("Files Added", f"Added {added_count} M4A files from directory.")
            else:
                messagebox.showwarning("No Files", "No M4A files found in the selected directory.")
    
    def clear_files(self):
        """Clear the file list."""
        self.input_files.clear()
        self.file_listbox.delete(0, tk.END)
    
    def browse_output_directory(self):
        """Browse for output directory."""
        directory = filedialog.askdirectory(title="Select Output Directory")
        if directory:
            self.output_directory.set(directory)
    
    def start_conversion(self):
        """Start the conversion process in a separate thread."""
        if not self.input_files:
            messagebox.showwarning("No Files", "Please add some M4A files to convert.")
            return
        
        if not self.output_directory.get():
            messagebox.showwarning("No Output Directory", "Please select an output directory.")
            return
        
        # Disable the convert button during conversion
        self.convert_button.configure(state="disabled")
        
        # Start conversion in a separate thread
        conversion_thread = threading.Thread(target=self.convert_files)
        conversion_thread.daemon = True
        conversion_thread.start()
    
    def convert_files(self):
        """Convert all files in the list."""
        total_files = len(self.input_files)
        successful_conversions = 0
        failed_conversions = 0
        
        output_dir = Path(self.output_directory.get())
        output_dir.mkdir(parents=True, exist_ok=True)
        
        for i, input_file in enumerate(self.input_files):
            try:
                input_path = Path(input_file)
                output_path = output_dir / f"{input_path.stem}.mp3"
                
                # Update status
                self.status_var.set(f"Converting: {input_path.name}")
                
                # Load and convert
                audio = AudioSegment.from_file(str(input_path), format="m4a")
                audio.export(str(output_path), format="mp3", bitrate=self.quality.get())
                
                successful_conversions += 1
                
            except Exception as e:
                print(f"Error converting {input_file}: {str(e)}")
                failed_conversions += 1
            
            # Update progress
            progress = ((i + 1) / total_files) * 100
            self.progress_var.set(progress)
            self.root.update_idletasks()
        
        # Show completion message
        self.status_var.set(f"Completed: {successful_conversions} successful, {failed_conversions} failed")
        self.convert_button.configure(state="normal")
        
        if failed_conversions == 0:
            messagebox.showinfo(
                "Conversion Complete", 
                f"Successfully converted {successful_conversions} files!"
            )
        else:
            messagebox.showwarning(
                "Conversion Complete with Errors", 
                f"Successful: {successful_conversions}\nFailed: {failed_conversions}\n\nCheck console for error details."
            )


def main():
    """Main function to run the GUI application."""
    root = tk.Tk()
    app = M4AToMP3GUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()