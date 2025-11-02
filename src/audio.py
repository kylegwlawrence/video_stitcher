from moviepy.audio.fx.all import audio_normalize, volumex
from moviepy.video.VideoClip import VideoClip
from utils.helpers import log


def process_audio(clip: VideoClip, volume: float = 1.0) -> VideoClip:
    """
    Normalize audio and apply volume adjustment. Handles no audio gracefully.

    Args:
        clip: Video clip to process.
        volume: Volume multiplier (1.0 = original volume).

    Returns:
        Video clip with processed audio.

    Raises:
        ValueError: If volume is negative.
        RuntimeError: If audio processing fails.
    """
    if volume < 0:
        raise ValueError(f"Volume must be non-negative, got {volume}")

    if clip.audio:
        try:
            clip = clip.fx(audio_normalize)
            if volume != 1.0:
                clip = clip.fx(volumex, volume)
        except Exception as e:
            raise RuntimeError(f"Failed to process audio: {e}")

    return clip


if __name__ == "__main__":
    # Example: Test audio normalization
    from moviepy.editor import VideoFileClip
    try:
        clip = VideoFileClip("test.mp4")
        processed = process_audio(clip, volume=0.8)
        if processed.audio:
            processed.audio.write_audiofile("test_audio_normalized.mp3")
        else:
            log("No audio track in video")
        clip.close()
        processed.close()
    except Exception as e:
        log(f"Error: {e}")
        exit(1)
