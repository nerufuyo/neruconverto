<img src=".github/banner.jpg" alt="NeruConverto, M4A to MP3, as one wave that goes in smooth and comes out in steps" width="100%">

# NeruConverto

M4A goes in, MP3 comes out. With [FFmpeg](https://ffmpeg.org/download.html) installed, this is all you need:

```sh
python simple_converter.py song.m4a
```

The MP3 lands next to the original, at 192k, and replaces one with the same name. For a whole folder, including the folders inside it, and a better quality:

```sh
python simple_converter.py music/ mp3/ 320k
```

Quality is `128k`, `192k`, `256k` or `320k`.

## If you want something else

These need `pip install -r requirements.txt` first.

| You want | Run |
| --- | --- |
| a window with a file list and a progress bar | `python m4a_to_mp3_gui.py` |
| to see what is in a file | `python m4a_to_mp3_ffmpeg.py song.m4a --info` |
| to choose the output name | `python m4a_to_mp3_ffmpeg.py song.m4a -o other.mp3 --quality 320k` |
| only the top folder, or all of them | `python m4a_to_mp3_ffmpeg.py music/ --directory`, add `--recursive` |
| the same through pydub | `m4a_to_mp3_converter.py`, or `batch_converter.py` for a folder at 192k |

The window and the two pydub scripts may fail on Python 3.13 and newer, because `audioop` was removed from Python. The other two scripts don't need it.

`python setup.py` checks Python and FFmpeg and installs the requirements. It is a helper script, not a package setup.

This project is open source and available under the MIT License.
