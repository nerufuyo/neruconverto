#!/usr/bin/env python3
"""
Sample usage of NeruConverto M4A to MP3 Converter
"""

from pathlib import Path
import sys

# Add the current directory to path to import our modules
sys.path.append(str(Path(__file__).parent))

# Example usage of the simple converter
if __name__ == "__main__":
    print("🎵 NeruConverto Sample Usage")
    print("=" * 30)
    print()
    print("To convert a single file:")
    print("  python simple_converter.py your_song.m4a")
    print()
    print("To convert all M4A files in a directory:")
    print("  python simple_converter.py /path/to/your/music/folder")
    print()
    print("To convert with high quality:")
    print("  python simple_converter.py your_song.m4a output.mp3 320k")
    print()
    print("Available converters:")
    print("  - simple_converter.py        (Recommended - works with any Python version)")
    print("  - m4a_to_mp3_ffmpeg.py      (Advanced features using ffmpeg-python)")
    print("  - m4a_to_mp3_gui.py         (GUI version - may have issues with Python 3.13+)")
    print("  - batch_converter.py        (Simple batch processing)")
