#!/usr/bin/env python3
"""
Main orchestrator for video concatenation pipeline.
"""

import argparse
import sys
from typing import List
from moviepy.video.VideoClip import VideoClip
from src.input import load_clip_data
from src.clip import process_clip_sections
from src.padding import pad_clips
from src.stitch import stitch_clips
from src.config import VideoConfig
from utils.helpers import log


def main(
    input_file: str,
    output_file: str,
    max_width: int,
    max_height: int,
    volume: float
) -> None:
    """
    Main pipeline for video stitching.

    Args:
        input_file: Path to CSV or JSON input file.
        output_file: Path to output video file.
        max_width: Maximum width for processed clips.
        max_height: Maximum height for processed clips.
        volume: Volume multiplier for audio.

    Raises:
        Various exceptions from pipeline stages (FileNotFoundError, ValueError, etc.)
    """
    all_clips: List[VideoClip] = []
    padded_clips: List[VideoClip] = []

    try:
        # Create configuration
        config = VideoConfig(
            max_width=max_width,
            max_height=max_height,
            volume=volume
        )
        config.validate()

        # Load clip data
        log(f"Loading clip data from {input_file}")
        clip_data = load_clip_data(input_file)

        if not clip_data:
            raise ValueError("No video clips found in input file")

        # Process each video file
        log(f"Processing {len(clip_data)} video files")
        for filename, sections in clip_data:
            try:
                clips = process_clip_sections(
                    filename,
                    sections,
                    max_width=max_width,
                    max_height=max_height,
                    volume=volume
                )
                all_clips.extend(clips)
            except Exception as e:
                log(f"Error processing {filename}: {e}")
                raise

        if not all_clips:
            raise ValueError("No clips were successfully processed")

        # Pad clips to uniform dimensions
        log("Padding clips to uniform size")
        padded_clips = pad_clips(all_clips)

        # Stitch clips together
        log("Starting concatenation")
        stitch_clips(padded_clips, output_file, config)

        log("Done!")

    except KeyboardInterrupt:
        log("Operation cancelled by user")
        raise
    except Exception as e:
        log(f"Pipeline failed: {e}")
        raise
    finally:
        # Clean up resources
        log("Cleaning up resources...")
        for clip in all_clips:
            try:
                clip.close()
            except Exception:
                pass
        for clip in padded_clips:
            try:
                clip.close()
            except Exception:
                pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Video concatenator pipeline - stitch multiple videos together",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    parser.add_argument(
        "--input_file",
        required=True,
        help="CSV or JSON input file with video paths and sections"
    )
    parser.add_argument(
        "--output_file",
        required=True,
        help="Output video file path"
    )
    parser.add_argument(
        "--max_width",
        type=int,
        default=1920,
        help="Maximum width for processed clips"
    )
    parser.add_argument(
        "--max_height",
        type=int,
        default=1080,
        help="Maximum height for processed clips"
    )
    parser.add_argument(
        "--volume",
        type=float,
        default=1.0,
        help="Volume multiplier (1.0 = original volume)"
    )
    args = parser.parse_args()

    try:
        main(
            args.input_file,
            args.output_file,
            args.max_width,
            args.max_height,
            args.volume
        )
    except Exception as e:
        log(f"Fatal error: {e}")
        sys.exit(1)
