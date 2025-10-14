# NeruConverto - M4A to MP3 Converter

A comprehensive Python-based audio converter that transforms M4A files to MP3 format with multiple usage options: command-line interface, GUI application, and batch processing.

## Features

- ✅ **Multiple interfaces**: Command-line, GUI, and batch processing
- ✅ **High-quality conversion**: Supports multiple bitrate options (128k, 192k, 256k, 320k)
- ✅ **Batch processing**: Convert entire directories with recursive search
- ✅ **User-friendly**: Simple drag-and-drop GUI interface
- ✅ **Cross-platform**: Works on Windows, macOS, and Linux
- ✅ **Progress tracking**: Real-time conversion progress display
- ✅ **Error handling**: Comprehensive error reporting and validation

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/nerufuyo/neruconverto.git
   cd neruconverto
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install pydub
   ```

3. **Additional requirements for certain platforms:**
   
   **For macOS:**
   ```bash
   brew install ffmpeg
   ```
   
   **For Ubuntu/Debian:**
   ```bash
   sudo apt update
   sudo apt install ffmpeg
   ```
   
   **For Windows:**
   - Download FFmpeg from https://ffmpeg.org/download.html
   - Add FFmpeg to your system PATH

## Usage

### 1. Command-Line Interface (Advanced)

The main converter script (`m4a_to_mp3_converter.py`) offers the most features and flexibility.

#### Basic Usage

```bash
# Convert a single file
python m4a_to_mp3_converter.py song.m4a

# Convert with custom output name
python m4a_to_mp3_converter.py song.m4a -o converted_song.mp3

# Convert with specific quality
python m4a_to_mp3_converter.py song.m4a --quality 320k
```

#### Directory Processing

```bash
# Convert all M4A files in a directory
python m4a_to_mp3_converter.py /path/to/music/folder --directory

# Convert directory with custom output location
python m4a_to_mp3_converter.py /path/to/music --directory -o /path/to/output

# Convert recursively (including subdirectories)
python m4a_to_mp3_converter.py /path/to/music --directory --recursive
```

#### File Information

```bash
# Get information about an audio file
python m4a_to_mp3_converter.py song.m4a --info
```

#### Command-Line Options

```
positional arguments:
  input                 Input M4A file or directory path

optional arguments:
  -h, --help            show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Output MP3 file or directory path (optional)
  --directory           Process all M4A files in the input directory
  --recursive           Search subdirectories recursively (use with --directory)
  --quality QUALITY     MP3 quality/bitrate (choices: 128k, 192k, 256k, 320k)
  --info                Show file information without converting
```

### 2. GUI Application (User-Friendly)

For users who prefer a graphical interface:

```bash
python m4a_to_mp3_gui.py
```

#### GUI Features:
- **Add Files**: Select individual M4A files
- **Add Directory**: Add all M4A files from a folder
- **Quality Selection**: Choose from 128k, 192k, 256k, or 320k
- **Progress Bar**: Real-time conversion progress
- **Batch Processing**: Convert multiple files at once

### 3. Batch Converter (Simple)

For quick and simple batch conversions:

```bash
# Convert a single file
python batch_converter.py song.m4a

# Convert all files in a directory
python batch_converter.py /path/to/music/folder

# Convert with custom output directory
python batch_converter.py /path/to/music /path/to/output
```

## Examples

### Example 1: Convert a Single File

```bash
python m4a_to_mp3_converter.py "My Song.m4a" --quality 320k
```

### Example 2: Convert Entire Music Library

```bash
python m4a_to_mp3_converter.py "/Users/john/Music" --directory --recursive --quality 256k -o "/Users/john/Converted_Music"
```

### Example 3: Using the GUI

1. Run `python m4a_to_mp3_gui.py`
2. Click "Add Files" or "Add Directory"
3. Select your M4A files or folder
4. Choose output directory
5. Select quality (192k recommended)
6. Click "Convert Files"

## Quality Settings

| Quality | Bitrate | File Size | Audio Quality |
|---------|---------|-----------|---------------|
| 128k    | 128 kbps| Smallest  | Good          |
| 192k    | 192 kbps| Small     | Very Good     |
| 256k    | 256 kbps| Medium    | Excellent     |
| 320k    | 320 kbps| Largest   | Maximum       |

**Recommendation**: 192k provides the best balance of quality and file size for most users.

## File Structure

```
neruconverto/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── m4a_to_mp3_converter.py     # Main CLI converter (advanced features)
├── m4a_to_mp3_gui.py           # GUI application
├── batch_converter.py          # Simple batch converter
└── .git/                       # Git repository files
```

## Troubleshooting

### Common Issues

1. **"No module named 'pydub'" error:**
   ```bash
   pip install pydub
   ```

2. **"AudioSegment" format not recognized:**
   - Install FFmpeg (see installation instructions above)
   - Ensure FFmpeg is in your system PATH

3. **Permission denied errors:**
   - Check file permissions
   - Ensure output directory is writable
   - Run with appropriate permissions

4. **Memory issues with large files:**
   - Close other applications
   - Process files individually instead of batch processing
   - Use lower quality settings temporarily

### Getting Help

If you encounter issues:

1. Check that all dependencies are installed correctly
2. Verify that FFmpeg is properly installed and accessible
3. Ensure input files are valid M4A format
4. Check file and directory permissions

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the [MIT License](LICENSE).

## Author

Created by [nerufuyo](https://github.com/nerufuyo)

---

## Changelog

### Version 1.0.0
- Initial release
- Command-line interface with full features
- GUI application with drag-and-drop support
- Batch processing capabilities
- Multiple quality options
- Recursive directory processing
- Comprehensive error handling
