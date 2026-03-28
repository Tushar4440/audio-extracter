# Audio Extractor

A simple cross-platform desktop app built with Python and Tkinter to extract audio tracks from video files using FFmpeg.

## 🚀 What this project does
- GUI-based video file import (`.mp4`, `.mkv`, `.avi`, `.mov`, etc.)
- Lists all audio streams present in the file
- Lets the user select a specific audio track
- Extracts the chosen track into one of several formats (`mp3`, `wav`, `aac`, `flac`, `ogg`, `m4a`)
- Saves output to `outputs/` folder with a descriptive filename

## 🛠️ Tech stack
- Python 3
- Tkinter (desktop GUI)
- FFmpeg CLI (core audio/video processing)

## 📁 Files
- `main.py`: main app UI and behavior
- `utils/extractor.py`: logic for stream detection and audio extraction
- `requirements.txt` (project dependencies) 

## ✅ Features for interview talking points
- Invokes `ffmpeg` via `subprocess` to read stream metadata and perform extraction
- Handles basic input validation with user feedback (`messagebox`)
- Outputs structured path `outputs/<video>_track<N>.<format>`
- Encapsulates responsibilities in separated GUI and utility modules
- Easy to extend with drag-and-drop, progress bar, batch extraction, permission checks

## 💡 Usage
1. Install Python 3.10+.
2. Install FFmpeg on system PATH.
3. (Optional) create and activate a virtual environment.
4. Install Python requirements:

```bash
pip install -r requirements.txt
```

5. Run app:

```bash
python main.py
```

6. In GUI:
- Click *Browse* and pick a video file
- Select audio track under *Available Audio Tracks*
- Choose output format
- Click *Extract Audio*
- Success message shows output file path

## 🛠️ Build an EXE (Windows)
1. Install PyInstaller:

```bash
pip install pyinstaller
```

2. Build with one-folder or one-file:

- One-folder (easier debug):

```bash
pyinstaller --noconfirm --onedir --windowed main.py
```

- One-file (single executable):

```bash
pyinstaller --noconfirm --onefile --windowed main.py
```

3. Copy `outputs/` and ensure FFmpeg is installed on the target machine.
4. Run `dist\main.exe` and use app as usual.

## ⚙️ Notes
- `ffmpeg` must be installed and accessible in your OS PATH.
- If no audio track is found, `Available Audio Tracks` remains empty.
- Output codec is currently hardcoded to AAC; format extension is set by UI.

## 🔧 Future improvements
- Add support for extracting by codec selection (copy rather than re-encode)
- Add CLI mode for automation
- Add robust FFmpeg error handling and progress updates
- Add tests for `list_audio_streams` parsing and output naming

## 🎯 Interview message
"This project demonstrates practical desktop app design, modular code separation, and media processing by integrating Python GUI with system tools. It’s a great showcase of handling real-world media files, user workflows, and easy extensibility."