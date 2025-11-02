from typing import List, Optional
from moviepy.editor import concatenate_videoclips
from moviepy.video.VideoClip import VideoClip
from src.config import VideoConfig
from utils.helpers import log


def stitch_clips(
    clips: List[VideoClip],
    output_file: str,
    config: Optional[VideoConfig] = None
) -> None:
    """
    Concatenate clips and save to output file.

    Args:
        clips: List of video clips to concatenate.
        output_file: Path to output video file.
        config: Optional video configuration. Uses defaults if not provided.

    Raises:
        ValueError: If clips list is empty or output_file is invalid.
        RuntimeError: If concatenation or export fails.
    """
    if not clips:
        raise ValueError("Cannot stitch empty list of clips")

    if not output_file or not output_file.strip():
        raise ValueError("Output file path cannot be empty")

    if config is None:
        config = VideoConfig()
    else:
        config.validate()

    log("Adjusting FPS and concatenating clips")

    try:
        # Get target FPS from clips
        fps_values = [clip.fps for clip in clips if hasattr(clip, 'fps') and clip.fps]
        if not fps_values:
            raise ValueError("No clips have valid FPS values")

        target_fps = max(fps_values)
        clips_fps_adjusted = [clip.set_fps(target_fps) for clip in clips]
    except Exception as e:
        raise RuntimeError(f"Failed to adjust FPS: {e}")

    try:
        final_clip = concatenate_videoclips(clips_fps_adjusted, method="compose")
    except Exception as e:
        raise RuntimeError(f"Failed to concatenate clips: {e}")

    log(f"Exporting final video to {output_file}")

    try:
        final_clip.write_videofile(
            output_file,
            codec=config.codec,
            audio_codec=config.audio_codec,
            fps=target_fps,
            audio_bitrate=config.audio_bitrate,
            audio=True
        )
    except Exception as e:
        raise RuntimeError(f"Failed to write video file: {e}")
    finally:
        # Clean up final clip
        try:
            final_clip.close()
        except Exception:
            pass


if __name__ == "__main__":
    # Example: Test concatenation
    from moviepy.editor import VideoFileClip
    try:
        clips = [VideoFileClip("section_0.mp4"), VideoFileClip("section_1.mp4")]
        stitch_clips(clips, "final_test.mp4")
        for c in clips:
            c.close()
    except Exception as e:
        log(f"Error: {e}")
        exit(1)
