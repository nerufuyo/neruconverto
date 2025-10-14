#!/usr/bin/env python3
"""
M4A to MP3 Converter using FFmpeg
A Python script to convert M4A audio files to MP3 format using ffmpeg-python.
This version works with Python 3.13+ where audioop module is not available.
"""

import os
import sys
import argparse
import subprocess
from pathlib import Path
from typing import List, Optional
import ffmpeg


class M4AToMP3ConverterFFmpeg:
    """A class to handle M4A to MP3 conversion using FFmpeg."""
    
    def __init__(self, quality: str = "192k"):
        """
        Initialize the converter with specified quality.
        
        Args:
            quality (str): Audio quality for MP3 output (default: "192k")
        """
        self.quality = quality
        self.supported_formats = ['.m4a', '.M4A']
        
        # Check if ffmpeg is available
        if not self._check_ffmpeg():
            raise RuntimeError("FFmpeg is not installed or not available in PATH")
    
    def _check_ffmpeg(self) -> bool:
        """Check if FFmpeg is available."""
        try:
            subprocess.run(['ffmpeg', '-version'], 
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL, 
                         check=True)
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False
    
    def convert_single_file(self, input_path: Path, output_path: Optional[Path] = None) -> bool:
        """
        Convert a single M4A file to MP3.
        
        Args:
            input_path (Path): Path to the input M4A file
            output_path (Path, optional): Path for the output MP3 file
            
        Returns:
            bool: True if conversion was successful, False otherwise
        """
        try:
            # Validate input file
            if not input_path.exists():
                print(f"Error: Input file '{input_path}' does not exist.")
                return False
            
            if input_path.suffix.lower() not in ['.m4a']:
                print(f"Error: '{input_path}' is not an M4A file.")
                return False
            
            # Set output path if not provided
            if output_path is None:
                output_path = input_path.with_suffix('.mp3')
            
            print(f"Converting: {input_path.name} -> {output_path.name}")
            
            # Convert using ffmpeg-python
            (
                ffmpeg
                .input(str(input_path))
                .output(str(output_path), 
                       acodec='mp3', 
                       audio_bitrate=self.quality)
                .overwrite_output()
                .run(quiet=True)
            )
            
            print(f"✅ Successfully converted: {output_path.name}")
            return True
            
        except ffmpeg.Error as e:
            print(f"❌ FFmpeg error converting {input_path.name}: {e}")
            return False
        except Exception as e:
            print(f"❌ Error converting {input_path.name}: {str(e)}")
            return False
    
    def convert_directory(self, input_dir: Path, output_dir: Optional[Path] = None, recursive: bool = False) -> dict:
        """
        Convert all M4A files in a directory to MP3.
        
        Args:
            input_dir (Path): Directory containing M4A files
            output_dir (Path, optional): Directory for output MP3 files
            recursive (bool): Whether to search subdirectories
            
        Returns:
            dict: Results summary with success/failure counts
        """
        if not input_dir.exists() or not input_dir.is_dir():
            print(f"Error: Directory '{input_dir}' does not exist.")
            return {"success": 0, "failed": 0, "files": []}
        
        # Set output directory
        if output_dir is None:
            output_dir = input_dir
        else:
            output_dir.mkdir(parents=True, exist_ok=True)
        
        # Find M4A files
        pattern = "**/*.m4a" if recursive else "*.m4a"
        m4a_files = list(input_dir.glob(pattern))
        
        # Also search for uppercase extension
        pattern_upper = "**/*.M4A" if recursive else "*.M4A"
        m4a_files.extend(list(input_dir.glob(pattern_upper)))
        
        if not m4a_files:
            print(f"No M4A files found in '{input_dir}'")
            return {"success": 0, "failed": 0, "files": []}
        
        print(f"Found {len(m4a_files)} M4A file(s) to convert...")
        
        results = {"success": 0, "failed": 0, "files": []}
        
        for m4a_file in m4a_files:
            # Create corresponding output path
            if recursive and output_dir != input_dir:
                relative_path = m4a_file.relative_to(input_dir)
                output_file = output_dir / relative_path.with_suffix('.mp3')
                output_file.parent.mkdir(parents=True, exist_ok=True)
            else:
                output_file = output_dir / f"{m4a_file.stem}.mp3"
            
            success = self.convert_single_file(m4a_file, output_file)
            
            if success:
                results["success"] += 1
            else:
                results["failed"] += 1
            
            results["files"].append({
                "input": str(m4a_file),
                "output": str(output_file),
                "success": success
            })
        
        return results
    
    def get_file_info(self, file_path: Path) -> dict:
        """
        Get information about an audio file using FFprobe.
        
        Args:
            file_path (Path): Path to the audio file
            
        Returns:
            dict: File information including duration, format, etc.
        """
        try:
            probe = ffmpeg.probe(str(file_path))
            
            # Get the first audio stream
            audio_stream = next((stream for stream in probe['streams'] 
                               if stream['codec_type'] == 'audio'), None)
            
            if not audio_stream:
                return {"error": "No audio stream found"}
            
            duration = float(probe['format'].get('duration', 0))
            file_size = int(probe['format'].get('size', 0))
            
            return {
                "duration": duration,
                "channels": int(audio_stream.get('channels', 0)),
                "sample_rate": int(audio_stream.get('sample_rate', 0)),
                "bitrate": int(audio_stream.get('bit_rate', 0)),
                "codec": audio_stream.get('codec_name', 'unknown'),
                "file_size": file_size
            }
        except Exception as e:
            return {"error": str(e)}


def main():
    """Main function to handle command line arguments and execute conversion."""
    parser = argparse.ArgumentParser(
        description="Convert M4A audio files to MP3 format using FFmpeg",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert a single file
  python m4a_to_mp3_ffmpeg.py input.m4a
  
  # Convert with custom output name
  python m4a_to_mp3_ffmpeg.py input.m4a -o output.mp3
  
  # Convert all M4A files in a directory
  python m4a_to_mp3_ffmpeg.py /path/to/directory --directory
  
  # Convert with custom quality
  python m4a_to_mp3_ffmpeg.py input.m4a --quality 320k
  
  # Convert directory recursively
  python m4a_to_mp3_ffmpeg.py /path/to/directory --directory --recursive
        """
    )
    
    parser.add_argument(
        "input",
        help="Input M4A file or directory path"
    )
    
    parser.add_argument(
        "-o", "--output",
        help="Output MP3 file or directory path (optional)"
    )
    
    parser.add_argument(
        "--directory",
        action="store_true",
        help="Process all M4A files in the input directory"
    )
    
    parser.add_argument(
        "--recursive",
        action="store_true",
        help="Search subdirectories recursively (use with --directory)"
    )
    
    parser.add_argument(
        "--quality",
        default="192k",
        choices=["128k", "192k", "256k", "320k"],
        help="MP3 quality/bitrate (default: 192k)"
    )
    
    parser.add_argument(
        "--info",
        action="store_true",
        help="Show file information without converting"
    )
    
    args = parser.parse_args()
    
    try:
        # Initialize converter
        converter = M4AToMP3ConverterFFmpeg(quality=args.quality)
    except RuntimeError as e:
        print(f"Error: {e}")
        print("Please install FFmpeg and ensure it's available in your PATH.")
        sys.exit(1)
    
    input_path = Path(args.input)
    output_path = Path(args.output) if args.output else None
    
    # Show file info only
    if args.info:
        if input_path.is_file():
            info = converter.get_file_info(input_path)
            print(f"\nFile Information for: {input_path.name}")
            print("-" * 40)
            if "error" in info:
                print(f"Error: {info['error']}")
            else:
                print(f"Duration: {info['duration']:.2f} seconds")
                print(f"Channels: {info['channels']}")
                print(f"Sample Rate: {info['sample_rate']} Hz")
                print(f"Bitrate: {info['bitrate']} bps")
                print(f"Codec: {info['codec']}")
                print(f"File Size: {info['file_size']} bytes")
        else:
            print("Info option only works with single files.")
        return
    
    # Process directory
    if args.directory:
        if not input_path.is_dir():
            print(f"Error: '{input_path}' is not a directory.")
            sys.exit(1)
        
        results = converter.convert_directory(
            input_path, 
            output_path, 
            recursive=args.recursive
        )
        
        print(f"\nConversion Summary:")
        print(f"✅ Successful: {results['success']}")
        print(f"❌ Failed: {results['failed']}")
        
    # Process single file
    else:
        if not input_path.is_file():
            print(f"Error: '{input_path}' is not a file.")
            sys.exit(1)
        
        success = converter.convert_single_file(input_path, output_path)
        
        if not success:
            sys.exit(1)
    
    print("\nConversion completed!")


if __name__ == "__main__":
    main()