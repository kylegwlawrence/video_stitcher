"""
Configuration management for video stitching pipeline.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class VideoConfig:
    """Configuration for video processing pipeline."""

    max_width: int = 1920
    max_height: int = 1080
    codec: str = "libx264"
    audio_codec: str = "aac"
    audio_bitrate: str = "192k"
    volume: float = 1.0

    def validate(self) -> None:
        """
        Validate configuration parameters.

        Raises:
            ValueError: If any parameter is invalid.
        """
        if self.max_width <= 0:
            raise ValueError(f"max_width must be positive, got {self.max_width}")
        if self.max_height <= 0:
            raise ValueError(f"max_height must be positive, got {self.max_height}")
        if self.volume < 0:
            raise ValueError(f"volume must be non-negative, got {self.volume}")
        if not self.codec:
            raise ValueError("codec cannot be empty")
        if not self.audio_codec:
            raise ValueError("audio_codec cannot be empty")
