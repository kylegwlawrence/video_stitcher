from typing import List
from moviepy.editor import CompositeVideoClip, ColorClip
from moviepy.video.VideoClip import VideoClip
from utils.helpers import log


def pad_clips(clips: List[VideoClip]) -> List[VideoClip]:
    """
    Pad clips with black bars to unify width and height.

    Args:
        clips: List of video clips to pad.

    Returns:
        List of padded clips with uniform dimensions.

    Raises:
        ValueError: If clips list is empty or contains invalid clips.
        RuntimeError: If padding operation fails.
    """
    if not clips:
        raise ValueError("Cannot pad empty list of clips")

    if not all(hasattr(clip, 'w') and hasattr(clip, 'h') and hasattr(clip, 'duration') for clip in clips):
        raise ValueError("All clips must have width, height, and duration attributes")

    try:
        final_width = max(clip.w for clip in clips)
        final_height = max(clip.h for clip in clips)
    except Exception as e:
        raise ValueError(f"Failed to determine clip dimensions: {e}")

    if final_width <= 0 or final_height <= 0:
        raise ValueError(f"Invalid dimensions: width={final_width}, height={final_height}")

    padded_clips: List[VideoClip] = []

    try:
        for idx, clip in enumerate(clips):
            log(f"Padding clip {idx+1}/{len(clips)}")

            try:
                background = ColorClip(
                    size=(final_width, final_height),
                    color=(0, 0, 0),
                    duration=clip.duration
                )
                # Set FPS to match clip to avoid issues
                if hasattr(clip, 'fps') and clip.fps:
                    background = background.set_fps(clip.fps)

                padded_clip = CompositeVideoClip([background, clip.set_position("center")])
                padded_clips.append(padded_clip)
            except Exception as e:
                raise RuntimeError(f"Failed to pad clip {idx}: {e}")
    except Exception:
        # Clean up any created clips on error
        for pc in padded_clips:
            try:
                pc.close()
            except Exception:
                pass
        raise

    return padded_clips


if __name__ == "__main__":
    # Example: Test padding with multiple clips
    from moviepy.editor import VideoFileClip
    try:
        clips = [VideoFileClip("test1.mp4"), VideoFileClip("test2.mp4")]
        padded = pad_clips(clips)
        padded[0].write_videofile("padded_test1.mp4")
        for c in clips + padded:
            c.close()
    except Exception as e:
        log(f"Error: {e}")
        exit(1)
