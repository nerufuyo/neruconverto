#!/usr/bin/env python3
"""
Batch M4A to MP3 Converter
A simple script for batch converting M4A files to MP3 with minimal configuration.
"""

import os
import sys
from pathlib import Path
from pydub import AudioSegment


def convert_m4a_to_mp3(input_path, output_path=None, quality="192k"):
    """
    Convert a single M4A file to MP3.
    
    Args:
        input_path: Path to input M4A file
        output_path: Path for output MP3 file (optional)
        quality: Bitrate quality for MP3 (default: 192k)
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        input_file = Path(input_path)
        
        if not input_file.exists():
            print(f"❌ File not found: {input_file}")
            return False
        
        if output_path is None:
            output_file = input_file.with_suffix('.mp3')
        else:
            output_file = Path(output_path)
        
        print(f"🔄 Converting: {input_file.name} -> {output_file.name}")
        
        # Load M4A and export as MP3
        audio = AudioSegment.from_file(str(input_file), format="m4a")
        audio.export(str(output_file), format="mp3", bitrate=quality)
        
        print(f"✅ Success: {output_file.name}")
        return True
        
    except Exception as e:
        print(f"❌ Error converting {input_path}: {e}")
        return False


def batch_convert_directory(directory_path, output_dir=None, recursive=False, quality="192k"):
    """
    Convert all M4A files in a directory.
    
    Args:
        directory_path: Directory containing M4A files
        output_dir: Output directory (optional, defaults to input directory)
        recursive: Search subdirectories (default: False)
        quality: MP3 bitrate quality (default: 192k)
    
    Returns:
        dict: Summary of conversion results
    """
    input_dir = Path(directory_path)
    
    if not input_dir.exists() or not input_dir.is_dir():
        print(f"❌ Directory not found: {input_dir}")
        return {"success": 0, "failed": 0}
    
    # Find M4A files
    if recursive:
        m4a_files = list(input_dir.rglob("*.m4a")) + list(input_dir.rglob("*.M4A"))
    else:
        m4a_files = list(input_dir.glob("*.m4a")) + list(input_dir.glob("*.M4A"))
    
    if not m4a_files:
        print(f"❌ No M4A files found in: {input_dir}")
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
            # Maintain directory structure for recursive conversion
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
    """Simple command-line interface for batch conversion."""
    print("🎵 M4A to MP3 Batch Converter")
    print("=" * 40)
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python batch_converter.py <input_file_or_directory> [output_directory]")
        print("\nExamples:")
        print("  python batch_converter.py song.m4a")
        print("  python batch_converter.py /path/to/music/folder")
        print("  python batch_converter.py /path/to/music /path/to/output")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    input_file_or_dir = Path(input_path)
    
    if input_file_or_dir.is_file():
        # Single file conversion
        success = convert_m4a_to_mp3(input_path, output_path)
        if success:
            print("\n🎉 Conversion completed successfully!")
        else:
            print("\n💥 Conversion failed!")
            sys.exit(1)
    
    elif input_file_or_dir.is_dir():
        # Directory batch conversion
        results = batch_convert_directory(input_path, output_path, recursive=True)
        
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