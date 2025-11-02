import os
import csv
import json
from typing import List, Tuple, Optional
from utils.helpers import parse_sections, log


def load_clip_data(filepath: str) -> List[Tuple[str, List[List[Optional[float]]]]]:
    """
    Load clip info from CSV or JSON.

    Args:
        filepath: Path to the input file (CSV or JSON).

    Returns:
        List of tuples: (filename, sections) where sections is a list of [start, end] pairs.

    Raises:
        FileNotFoundError: If the input file doesn't exist.
        ValueError: If the file format is unsupported or invalid.
        PermissionError: If the file cannot be read due to permissions.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Input file not found: {filepath}")

    if not os.access(filepath, os.R_OK):
        raise PermissionError(f"Cannot read input file: {filepath}")

    _, ext = os.path.splitext(filepath)
    clip_data: List[Tuple[str, List[List[Optional[float]]]]] = []

    try:
        if ext.lower() == ".csv":
            with open(filepath, newline='') as csvfile:
                reader = csv.DictReader(csvfile)
                for row_num, row in enumerate(reader, start=2):  # Start at 2 (header is row 1)
                    if "filename" not in row:
                        raise ValueError(f"Missing 'filename' column in CSV at row {row_num}")
                    filename = row["filename"]
                    if not filename:
                        raise ValueError(f"Empty filename at row {row_num}")
                    sections = parse_sections(row.get("sections", ""))
                    clip_data.append((filename, sections))
        elif ext.lower() == ".json":
            with open(filepath) as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError as e:
                    raise ValueError(f"Invalid JSON format: {e}")

                if not isinstance(data, list):
                    raise ValueError("JSON must contain a list of clip objects")

                for idx, item in enumerate(data):
                    if not isinstance(item, dict):
                        raise ValueError(f"JSON item {idx} must be an object")
                    if "filename" not in item:
                        raise ValueError(f"Missing 'filename' in JSON item {idx}")
                    filename = item["filename"]
                    if not filename:
                        raise ValueError(f"Empty filename in JSON item {idx}")
                    sections = item.get("sections", [])
                    if not isinstance(sections, list):
                        raise ValueError(f"'sections' must be a list in JSON item {idx}")
                    clip_data.append((filename, sections))
        else:
            raise ValueError(f"Unsupported file type: {ext}. Use CSV or JSON.")
    except (OSError, IOError) as e:
        raise IOError(f"Error reading file {filepath}: {e}")

    if not clip_data:
        log("Warning: No clip data found in input file")

    return clip_data


def generate_input_file(
    folder: str,
    output_file: str = "clips.csv",
    file_format: str = "csv"
) -> None:
    """
    Automatically generate CSV or JSON of all videos in a folder.

    Args:
        folder: Folder containing video files.
        output_file: Name of the output file to create.
        file_format: Format of output file ('csv' or 'json').

    Raises:
        FileNotFoundError: If the folder doesn't exist.
        ValueError: If the file format is unsupported.
        PermissionError: If cannot write to output file.
    """
    if not os.path.exists(folder):
        raise FileNotFoundError(f"Folder not found: {folder}")

    if not os.path.isdir(folder):
        raise ValueError(f"Path is not a directory: {folder}")

    try:
        videos = [
            f for f in os.listdir(folder)
            if f.lower().endswith((".mp4", ".mov", ".avi", ".mkv"))
        ]
    except PermissionError:
        raise PermissionError(f"Cannot read directory: {folder}")

    if not videos:
        log(f"Warning: No video files found in {folder}")

    try:
        if file_format.lower() == "csv":
            with open(output_file, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["filename", "sections"])
                writer.writeheader()
                for v in videos:
                    writer.writerow({"filename": os.path.join(folder, v), "sections": ""})
            log(f"CSV generated: {output_file}")
        elif file_format.lower() == "json":
            data = [{"filename": os.path.join(folder, v), "sections": []} for v in videos]
            with open(output_file, "w") as f:
                json.dump(data, f, indent=2)
            log(f"JSON generated: {output_file}")
        else:
            raise ValueError(f"Unsupported format: {file_format}. Choose 'csv' or 'json'.")
    except (OSError, IOError) as e:
        raise IOError(f"Error writing output file {output_file}: {e}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Generate CSV/JSON of video clips in a folder.")
    parser.add_argument("folder", help="Folder containing videos")
    parser.add_argument("--format", choices=["csv", "json"], default="csv")
    parser.add_argument("--output", help="Output file name", default=None)
    args = parser.parse_args()
    output_file = args.output or f"clips.{args.format}"

    try:
        generate_input_file(args.folder, output_file, args.format)
    except Exception as e:
        log(f"Error: {e}")
        exit(1)
