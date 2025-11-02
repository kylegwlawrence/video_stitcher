"""
Helper functions for VideoConcatenator
"""
from typing import List, Optional


def log(message: str) -> None:
    """
    Simple logger for video processing pipeline.

    Args:
        message: Message to log.
    """
    print(f"[VideoConcatenator] {message}")


def parse_sections(section_str: str) -> List[List[Optional[float]]]:
    """
    Parse a string like "0-2,3.5-5" into a list of [start, end] pairs.

    Handles empty values:
      - "" → full clip (returns empty list)
      - "0-" → trim start only
      - "-2" → trim end only

    Args:
        section_str: String representation of time sections.

    Returns:
        List of [start, end] pairs where start/end can be None.

    Raises:
        ValueError: If the section string format is invalid.

    Examples:
        >>> parse_sections("0-2,3.5-5")
        [[0.0, 2.0], [3.5, 5.0]]
        >>> parse_sections("1-")
        [[1.0, None]]
        >>> parse_sections("-2.5")
        [[None, 2.5]]
        >>> parse_sections("")
        []
    """
    sections: List[List[Optional[float]]] = []

    if not section_str.strip():
        return []

    for idx, part in enumerate(section_str.split(",")):
        part = part.strip()
        if not part:
            continue

        if "-" not in part:
            raise ValueError(f"Invalid section format at index {idx}: '{part}'. Expected format: 'start-end'")

        start_end = part.split("-")
        if len(start_end) > 2:
            raise ValueError(f"Invalid section format at index {idx}: '{part}'. Too many '-' separators")

        try:
            start: Optional[float] = float(start_end[0]) if start_end[0] else None
            end: Optional[float] = float(start_end[1]) if len(start_end) > 1 and start_end[1] else None
        except ValueError as e:
            raise ValueError(f"Invalid number format in section at index {idx}: '{part}'. Error: {e}")

        sections.append([start, end])

    return sections
