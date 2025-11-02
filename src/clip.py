import os
from typing import List, Optional
from moviepy.editor import VideoFileClip
from moviepy.video.VideoClip import VideoClip
from src.audio import process_audio
from utils.helpers import log


def process_clip_sections(
    filename: str,
    sections: List[List[Optional[float]]],
    max_width: int = 1920,
    max_height: int = 1080,
    volume: float = 1.0
) -> List[VideoClip]:
    """
    Process a single video file into multiple trimmed sections,
    resized to max_width/max_height, with audio processed.

    Args:
        filename: Path to the video file.
        sections: List of [start, end] time pairs in seconds. None means start/end of video.
        max_width: Maximum width for resized clips.
        max_height: Maximum height for resized clips.
        volume: Volume multiplier for audio (1.0 = original).

    Returns:
        List of processed video clips.

    Raises:
        FileNotFoundError: If the video file doesn't exist.
        ValueError: If max_width, max_height, or volume are invalid.
        IOError: If the video file cannot be read or is corrupted.
    """
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Video file not found: {filename}")

    if max_width <= 0:
        raise ValueError(f"max_width must be positive, got {max_width}")

    if max_height <= 0:
        raise ValueError(f"max_height must be positive, got {max_height}")

    if volume < 0:
        raise ValueError(f"volume must be non-negative, got {volume}")

    log(f"Processing file: {filename}")

    try:
        clip = VideoFileClip(filename)
    except Exception as e:
        raise IOError(f"Failed to load video file {filename}: {e}")

    processed_clips: List[VideoClip] = []

    if not sections:
        sections = [[None, None]]

    try:
        for idx, (start, end) in enumerate(sections):
            # Validate and set time bounds
            s = start if start is not None else 0
            e = end if end is not None else clip.duration

            if s < 0:
                raise ValueError(f"Section {idx}: start time cannot be negative ({s})")
            if e < 0:
                raise ValueError(f"Section {idx}: end time cannot be negative ({e})")
            if s >= e:
                raise ValueError(f"Section {idx}: start time ({s}) must be less than end time ({e})")
            if e > clip.duration:
                log(f"Warning: Section {idx} end time ({e}s) exceeds video duration ({clip.duration}s), clipping to video end")
                e = clip.duration

            try:
                subclip = clip.subclip(s, e)
            except Exception as e:
                raise ValueError(f"Failed to extract subclip [{s}, {e}] from section {idx}: {e}")

            # Resize proportionally
            try:
                scale_factor = min(1, max_width / subclip.w, max_height / subclip.h)
                subclip = subclip.resize(scale_factor)
            except Exception as e:
                raise ValueError(f"Failed to resize section {idx}: {e}")

            # Process audio
            try:
                subclip = process_audio(subclip, volume)
            except Exception as e:
                raise ValueError(f"Failed to process audio for section {idx}: {e}")

            processed_clips.append(subclip)
    except Exception:
        # Clean up resources on error
        clip.close()
        for pc in processed_clips:
            try:
                pc.close()
            except Exception:
                pass
        raise

    # Original clip no longer needed after processing
    clip.close()

    return processed_clips


if __name__ == "__main__":
    # Example: Test clip processing
    try:
        clips = process_clip_sections("test.mp4", [[0, 2], [3, 5]], max_width=1280, max_height=720)
        for i, c in enumerate(clips):
            c.write_videofile(f"section_{i}.mp4")
            c.close()
    except Exception as e:
        log(f"Error: {e}")
        exit(1)
