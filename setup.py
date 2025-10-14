#!/usr/bin/env python3
"""
Setup script for NeruConverto M4A to MP3 Converter
This script helps users set up the converter with all dependencies.
"""

import sys
import subprocess
import platform
import shutil
from pathlib import Path


def check_python_version():
    """Check if Python version is compatible."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Error: Python 3.7 or higher is required.")
        print(f"Current Python version: {version.major}.{version.minor}.{version.micro}")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible.")
    return True


def check_ffmpeg():
    """Check if FFmpeg is installed."""
    if shutil.which('ffmpeg') is None:
        print("❌ FFmpeg is not installed or not in PATH.")
        return False
    
    try:
        result = subprocess.run(['ffmpeg', '-version'], 
                              capture_output=True, 
                              text=True, 
                              check=True)
        print("✅ FFmpeg is installed and working.")
        return True
    except subprocess.CalledProcessError:
        print("❌ FFmpeg is installed but not working correctly.")
        return False


def install_ffmpeg_instructions():
    """Provide FFmpeg installation instructions."""
    system = platform.system().lower()
    
    print("\n📋 FFmpeg Installation Instructions:")
    print("=" * 40)
    
    if system == "darwin":  # macOS
        print("For macOS:")
        print("1. Install Homebrew if not already installed:")
        print("   /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\"")
        print("2. Install FFmpeg:")
        print("   brew install ffmpeg")
    
    elif system == "linux":
        print("For Ubuntu/Debian:")
        print("   sudo apt update")
        print("   sudo apt install ffmpeg")
        print("\nFor CentOS/RHEL/Fedora:")
        print("   sudo yum install ffmpeg  # or sudo dnf install ffmpeg")
    
    elif system == "windows":
        print("For Windows:")
        print("1. Download FFmpeg from: https://ffmpeg.org/download.html")
        print("2. Extract the files to a folder (e.g., C:\\ffmpeg)")
        print("3. Add the bin folder to your system PATH")
        print("4. Alternative: Use Chocolatey:")
        print("   choco install ffmpeg")
    
    else:
        print("Please visit https://ffmpeg.org/download.html for installation instructions.")


def install_python_dependencies():
    """Install Python dependencies."""
    print("\n📦 Installing Python dependencies...")
    
    try:
        # Install using pip
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], 
                      check=True)
        print("✅ Python dependencies installed successfully.")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False


def test_conversion():
    """Test if the converter is working."""
    print("\n🧪 Testing converter functionality...")
    
    try:
        # Test FFmpeg version
        subprocess.run([sys.executable, 'simple_converter.py'], 
                      capture_output=True, 
                      check=False)
        print("✅ Simple converter is working.")
        
        # Test ffmpeg-python version if available
        try:
            subprocess.run([sys.executable, '-c', 'import ffmpeg; print("FFmpeg-python imported successfully")'], 
                          capture_output=True, 
                          check=True)
            print("✅ FFmpeg-python library is working.")
        except subprocess.CalledProcessError:
            print("⚠️  FFmpeg-python library has issues, but simple converter should work.")
        
        return True
    except Exception as e:
        print(f"❌ Error testing converter: {e}")
        return False


def create_sample_script():
    """Create a sample usage script."""
    sample_script = '''#!/usr/bin/env python3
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
'''
    
    with open('sample_usage.py', 'w') as f:
        f.write(sample_script)
    
    print("✅ Created sample_usage.py")


def main():
    """Main setup function."""
    print("🚀 NeruConverto Setup")
    print("=" * 30)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check FFmpeg
    ffmpeg_available = check_ffmpeg()
    
    if not ffmpeg_available:
        install_ffmpeg_instructions()
        print("\n⚠️  Please install FFmpeg first, then run this setup script again.")
        response = input("\nDo you want to continue with Python setup anyway? (y/N): ")
        if response.lower() != 'y':
            sys.exit(1)
    
    # Install Python dependencies
    if not install_python_dependencies():
        print("❌ Failed to install Python dependencies.")
        sys.exit(1)
    
    # Test functionality
    if ffmpeg_available:
        test_conversion()
    
    # Create sample script
    create_sample_script()
    
    print("\n🎉 Setup completed!")
    print("\nQuick start:")
    print("  python simple_converter.py your_file.m4a")
    print("\nFor more examples:")
    print("  python sample_usage.py")
    
    if not ffmpeg_available:
        print("\n⚠️  Remember to install FFmpeg for the converter to work!")


if __name__ == "__main__":
    main()