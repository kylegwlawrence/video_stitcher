# Video Stitching Pipeline

A robust Python-based video concatenation and stitching pipeline that processes multiple video files, trims sections, resizes them, adjusts audio, pads to uniform dimensions, and concatenates them into a final output video.

**Note:** This project was comprehensively refactored with Claude Code to add type hints, error handling, resource management, and production-ready architecture.

## Features

- **Multi-format Input**: Supports CSV and JSON input files for video manifest
- **Video Processing**: Trim, resize, and process multiple video clips
- **Audio Processing**: Normalize audio and apply volume adjustments
- **Automatic Padding**: Unify clip dimensions with black bars
- **Flexible Configuration**: Configurable video codec, resolution, and audio settings
- **Robust Error Handling**: Comprehensive validation and error reporting
- **Type Safety**: Full type hints throughout the codebase
- **Resource Management**: Automatic cleanup of video clips and file handles

## Installation

### Requirements

- Python 3.8+
- FFmpeg (required by MoviePy)

### Install Dependencies

```bash
pip install -r requirements.txt
```

Dependencies:
- `moviepy>=2.0.0` - Video processing and editing
- `numpy>=1.23.0` - Numerical computing
- `imageio>=2.31.0` - Image I/O operations
- `imageio-ffmpeg>=0.4.10` - FFmpeg backend

## Usage

### Basic Usage

```bash
python3 main.py --input_file clips.csv --output_file output.mp4
```

### Advanced Usage

```bash
python3 main.py \
  --input_file clips.json \
  --output_file final_video.mp4 \
  --max_width 1280 \
  --max_height 720 \
  --volume 0.8
```

### Command-Line Arguments

- `--input_file` (required): Path to CSV or JSON input file
- `--output_file` (required): Path to output video file
- `--max_width` (optional): Maximum width for processed clips (default: 1920)
- `--max_height` (optional): Maximum height for processed clips (default: 1080)
- `--volume` (optional): Volume multiplier, 1.0 = original (default: 1.0)

## Input File Formats

### CSV Format

```csv
filename,sections
video1.mp4,0-10,20-30
video2.mp4,
video3.mov,5-
```

### JSON Format

```json
[
  {
    "filename": "video1.mp4",
    "sections": [[0, 10], [20, 30]]
  },
  {
    "filename": "video2.mp4",
    "sections": []
  },
  {
    "filename": "video3.mov",
    "sections": [[5, null]]
  }
]
```

### Section Format

Sections define time ranges to extract from videos:
- `"0-10"` or `[[0, 10]]` - Extract from 0 to 10 seconds
- `"5-"` or `[[5, null]]` - Extract from 5 seconds to end
- `"-20"` or `[[null, 20]]` - Extract from start to 20 seconds
- `""` or `[]` - Use entire video
- `"0-5,10-15"` - Multiple sections (CSV only)

## Generating Input Files

Automatically generate an input file from a folder of videos:

```bash
python3 src/input.py /path/to/videos --format csv --output clips.csv
```

Or for JSON:

```bash
python3 src/input.py /path/to/videos --format json --output clips.json
```

## Project Structure

```
video_stitching/
├── main.py                 # Main orchestrator and CLI entry point
├── src/                    # Source modules
│   ├── __init__.py
│   ├── config.py          # Configuration management (VideoConfig)
│   ├── input.py           # Load clip data from CSV/JSON
│   ├── clip.py            # Process and trim video clips
│   ├── audio.py           # Audio normalization and volume
│   ├── padding.py         # Pad clips to uniform dimensions
│   └── stitch.py          # Concatenate and export final video
├── utils/                  # Utility functions
│   ├── __init__.py
│   └── helpers.py         # Logging and section parsing
├── tests/                  # Unit tests
│   ├── __init__.py
│   ├── input.py
│   ├── clip.py
│   ├── audio.py
│   ├── padding.py
│   ├── stitch.py
│   └── helpers.py
└── requirements.txt        # Python dependencies
```

## Architecture

The pipeline follows a modular ETL (Extract, Transform, Load) pattern:

1. **Input**: Load and parse video manifest from CSV/JSON
2. **Processing**: Extract sections, resize, and normalize audio
3. **Padding**: Unify clip dimensions with black bars
4. **Stitching**: Concatenate clips and export final video

Each module includes:
- **Type hints** for all functions
- **Comprehensive error handling** with validation
- **Resource cleanup** to prevent memory leaks
- **Detailed documentation** with examples

## Configuration

The `VideoConfig` class (in [src/config.py](src/config.py)) manages video processing settings:

```python
from src.config import VideoConfig

config = VideoConfig(
    max_width=1920,
    max_height=1080,
    codec="libx264",
    audio_codec="aac",
    audio_bitrate="192k",
    volume=1.0
)
```

## Testing

Run all tests:

```bash
python3 -m unittest discover -s tests -v
```

Run specific test modules:

```bash
python3 -m unittest tests.helpers -v
python3 -m unittest tests.input -v
python3 -m unittest tests.clip -v
```

### Test Coverage

- `tests/helpers.py` - Section parsing and logging
- `tests/input.py` - CSV/JSON loading and generation
- `tests/clip.py` - Video processing and trimming
- `tests/audio.py` - Audio normalization
- `tests/padding.py` - Dimension unification
- `tests/stitch.py` - Video concatenation

All tests include proper setup/tearDown for resource cleanup.

## Error Handling

The pipeline includes robust error handling:

- **File validation**: Checks for file existence and permissions
- **Format validation**: Validates CSV/JSON structure and content
- **Input validation**: Validates dimensions, time ranges, and parameters
- **Resource cleanup**: Automatically closes video clips on errors
- **Detailed messages**: Context-specific error messages for debugging

Example error handling:

```python
try:
    from src.input import load_clip_data
    clip_data = load_clip_data("clips.csv")
except FileNotFoundError as e:
    print(f"Input file not found: {e}")
except ValueError as e:
    print(f"Invalid input format: {e}")
```

## Development

### Code Standards

- **Type hints**: All functions have complete type annotations
- **Docstrings**: Comprehensive documentation with Args/Returns/Raises
- **Error handling**: Validate inputs and handle edge cases
- **Resource management**: Explicit cleanup with try/finally blocks
- **Testing**: Unit tests with proper setup/tearDown

### Adding New Features

1. Create module in `src/` with type hints and error handling
2. Add configuration options to `VideoConfig` if needed
3. Write unit tests in `tests/`
4. Update main pipeline in `main.py`
5. Update this README

## Troubleshooting

### Common Issues

**ImportError: No module named 'moviepy'**
```bash
pip install -r requirements.txt
```

**FileNotFoundError: Video file not found**
- Check that video paths in input file are correct
- Use absolute paths or relative paths from working directory

**ValueError: Invalid dimensions**
- Ensure videos have valid width/height (> 0)
- Check that video files are not corrupted

**RuntimeError: Failed to write video file**
- Check disk space
- Ensure output directory exists and is writable
- Verify codec is supported by your FFmpeg installation

## License

This project is provided as-is for video processing workflows.

## Contributing

Contributions are welcome! Please ensure:
- All new code has type hints
- Error handling is comprehensive
- Unit tests are included
- Documentation is updated
