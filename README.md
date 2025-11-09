# Video-Clips-Generator

Generate video clips from timestamps in CSV format without re-encoding, preserving original video quality.

## Features

- Extract multiple clips from a single video using CSV timestamps
- No quality loss (uses FFmpeg stream copy)
- Automatic validation of extracted clips
- Support for YouTube video downloads via yt-dlp

## Prerequisites

### Required Software

1. **Python 3.6+**
2. **FFmpeg** - For video processing
3. **yt-dlp** (optional) - For downloading YouTube videos

### Installation

#### macOS
```bash
# Install FFmpeg
brew install ffmpeg

# Install yt-dlp (optional)
brew install yt-dlp
```

#### Ubuntu/Debian
```bash
# Install FFmpeg
sudo apt update
sudo apt install ffmpeg

# Install yt-dlp (optional)
sudo apt install yt-dlp
```

#### Windows
1. Download FFmpeg from [ffmpeg.org](https://ffmpeg.org/download.html)
2. Add FFmpeg to your PATH
3. Install yt-dlp: `pip install yt-dlp`

## Quick Start

### 1. Clone Repository
```bash
git clone <repository-url>
cd Video-Clips-Generator
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Prepare Your Video
Place your video file in the project directory and name it `input.mp4`, or update the `VIDEO_PATH` in `script.py`.

### 4. Create Timestamps CSV
Edit `timestamps.csv` with your desired clip timestamps:
```csv
start,end
00:36:53,00:38:01
00:40:33,00:41:35
01:15:20,01:16:45
```

### 5. Extract Clips
```bash
python script.py
```

### 6. Verify Quality (Optional)
```bash
python verify.py
```

## Usage

### Basic Clip Extraction

1. **Prepare timestamps file** (`timestamps.csv`):
   - Format: `HH:MM:SS`
   - Each row represents one clip
   - Ensure end time > start time

2. **Run extraction**:
   ```bash
   python script.py
   ```

3. **Find clips** in the `clips/` folder with names like `00-36-53_00-38-01.mp4`

### Advanced Usage

#### Custom Video and Output Paths
Edit variables in `script.py`:
```python
VIDEO_PATH = "your_video.mp4"
CSV_PATH = "your_timestamps.csv"
OUTPUT_FOLDER = "output_clips"
```

#### Download YouTube Videos
Use the commands from `YTDLP_CHEATSHEET.md`:

```bash
# List available formats
yt-dlp --list-formats <youtube-url>

# Download best quality
yt-dlp --cookies-from-browser chrome -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]" <youtube-url>
```

## File Structure

```
Video-Clips-Generator/
├── clips/                 # Output folder for generated clips
├── script.py             # Main extraction script
├── verify.py             # Quality verification script
├── timestamps.csv        # Input timestamps file
├── input.mp4            # Your source video
├── requirements.txt      # Python dependencies
├── YTDLP_CHEATSHEET.md  # YouTube download commands
└── README.md            # This file
```

## Scripts Overview

### `script.py`
- Main extraction script
- Reads timestamps from CSV
- Uses FFmpeg with `-c copy` for lossless extraction
- Creates clips in `clips/` folder

### `verify.py`
- Validates extracted clips
- Compares codec, resolution, and frame rate with source
- Checks clip duration and file integrity

### `timestamps.csv`
- Input file with start/end times
- Format: `start,end` with `HH:MM:SS` timestamps

## Troubleshooting

### Common Issues

1. **FFmpeg not found**
   - Ensure FFmpeg is installed and in PATH
   - Test: `ffmpeg -version`

2. **Empty or corrupted clips**
   - Check timestamp format (HH:MM:SS)
   - Ensure end time > start time
   - Verify source video is not corrupted

3. **Permission errors**
   - Ensure write permissions in project directory
   - Check if video file is not in use by another program

### Error Messages

- `⚠️ Skipping row X: End time before start time` - Fix timestamp order
- `❌ FFmpeg error` - Check FFmpeg installation and video file
- `❌ Failed to save` - Check disk space and permissions


