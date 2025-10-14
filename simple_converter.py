#!/usr/bin/env python3
"""
Simple M4A to MP3 Converter
A lightweight converter using subprocess and ffmpeg directly.
Works with any Python version and doesn't require additional audio libraries.
"""

import os
import sys
import subprocess
from pathlib import Path


def check_ffmpeg():
    """Check if FFmpeg is available."""
    try:
        result = subprocess.run(['ffmpeg', '-version'], 
                              capture_output=True, 
                              text=True, 
                              check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def convert_m4a_to_mp3(input_file, output_file=None, quality="192k"):
    """
    Convert M4A to MP3 using FFmpeg subprocess.
    
    Args:
        input_file: Path to input M4A file
        output_file: Path to output MP3 file (optional)
        quality: Bitrate quality (default: 192k)
    
    Returns:
        bool: True if successful, False otherwise
    """
    input_path = Path(input_file)
    
    if not input_path.exists():
        print(f"❌ Error: File '{input_path}' does not exist.")
        return False
    
    if input_path.suffix.lower() != '.m4a':
        print(f"❌ Error: File '{input_path}' is not an M4A file.")
        return False
    
    if output_file is None:
        output_path = input_path.with_suffix('.mp3')
    else:
        output_path = Path(output_file)
    
    print(f"🔄 Converting: {input_path.name} -> {output_path.name}")
    
    try:
        # FFmpeg command to convert M4A to MP3
        cmd = [
            'ffmpeg',
            '-i', str(input_path),      # Input file
            '-acodec', 'mp3',           # Output codec
            '-ab', quality,             # Audio bitrate
            '-y',                       # Overwrite output file
            str(output_path)            # Output file
        ]
        
        # Run the conversion
        result = subprocess.run(cmd, 
                              capture_output=True, 
                              text=True, 
                              check=True)
        
        print(f"✅ Success: {output_path.name}")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ FFmpeg error: {e}")
        print(f"Command output: {e.stderr}")
        return False
    except Exception as e:
        print(f"❌ Conversion error: {e}")
        return False


def convert_directory(directory, output_dir=None, recursive=False, quality="192k"):
    """
    Convert all M4A files in a directory.
    
    Args:
        directory: Input directory path
        output_dir: Output directory (optional)
        recursive: Search subdirectories (default: False)
        quality: MP3 bitrate quality (default: 192k)
    
    Returns:
        dict: Conversion results summary
    """
    input_dir = Path(directory)
    
    if not input_dir.exists() or not input_dir.is_dir():
        print(f"❌ Error: Directory '{input_dir}' does not exist.")
        return {"success": 0, "failed": 0}
    
    # Find M4A files
    if recursive:
        m4a_files = list(input_dir.rglob("*.m4a")) + list(input_dir.rglob("*.M4A"))
    else:
        m4a_files = list(input_dir.glob("*.m4a")) + list(input_dir.glob("*.M4A"))
    
    if not m4a_files:
        print(f"❌ No M4A files found in '{input_dir}'")
        return {"success": 0, "failed": 0}
    
    print(f"📁 Found {len(m4a_files)} M4A files to convert...")
    
    # Set output directory
    if output_dir:
        output_directory = Path(output_dir)
        output_directory.mkdir(parents=True, exist_ok=True)
    else:
        output_directory = input_dir
    
    success_count = 0
    failed_count = 0
    
    for m4a_file in m4a_files:
        # Create output path
        if recursive and output_dir:
            # Maintain directory structure
            relative_path = m4a_file.relative_to(input_dir)
            output_file = output_directory / relative_path.with_suffix('.mp3')
            output_file.parent.mkdir(parents=True, exist_ok=True)
        else:
            output_file = output_directory / f"{m4a_file.stem}.mp3"
        
        if convert_m4a_to_mp3(m4a_file, output_file, quality):
            success_count += 1
        else:
            failed_count += 1
    
    return {"success": success_count, "failed": failed_count}


def main():
    """Main function with simple command-line interface."""
    print("🎵 Simple M4A to MP3 Converter")
    print("=" * 40)
    
    # Check if FFmpeg is available
    if not check_ffmpeg():
        print("❌ Error: FFmpeg is not installed or not available in PATH.")
        print("Please install FFmpeg:")
        print("  macOS: brew install ffmpeg")
        print("  Ubuntu: sudo apt install ffmpeg")
        print("  Windows: Download from https://ffmpeg.org/")
        sys.exit(1)
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python simple_converter.py <input_file_or_directory> [output] [quality]")
        print("\nExamples:")
        print("  python simple_converter.py song.m4a")
        print("  python simple_converter.py song.m4a output.mp3")
        print("  python simple_converter.py /music/folder")
        print("  python simple_converter.py /music/folder /output/folder 320k")
        print("\nQuality options: 128k, 192k, 256k, 320k (default: 192k)")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    quality = sys.argv[3] if len(sys.argv) > 3 else "192k"
    
    # Validate quality
    if quality not in ["128k", "192k", "256k", "320k"]:
        print(f"❌ Invalid quality '{quality}'. Using default 192k.")
        quality = "192k"
    
    input_file_or_dir = Path(input_path)
    
    if input_file_or_dir.is_file():
        # Single file conversion
        success = convert_m4a_to_mp3(input_path, output_path, quality)
        if success:
            print("\n🎉 Conversion completed successfully!")
        else:
            print("\n💥 Conversion failed!")
            sys.exit(1)
    
    elif input_file_or_dir.is_dir():
        # Directory batch conversion
        results = convert_directory(input_path, output_path, recursive=True, quality=quality)
        
        print(f"\n📊 Conversion Summary:")
        print(f"✅ Successful: {results['success']}")
        print(f"❌ Failed: {results['failed']}")
        
        if results['success'] > 0:
            print("\n🎉 Batch conversion completed!")
        else:
            print("\n💥 No files were converted successfully!")
    
    else:
        print(f"❌ Path not found: {input_path}")
        sys.exit(1)


if __name__ == "__main__":
    main()