from __future__ import annotations

import subprocess
from enum import Enum
from pathlib import Path


class OutputFormat(str, Enum):
    ALAC = "alac"
    WAV = "wav"


def validate_output_format(filename: str, requested_format: OutputFormat) -> bool:
    suffix = Path(filename).suffix.lower()

    if requested_format == OutputFormat.ALAC:
        return suffix in {".m4a", ".mp4", ".alac", ".aac"}

    if requested_format == OutputFormat.WAV:
        return suffix == ".wav"

    return False


def build_ffmpeg_command(input_path: str, output_path: str, requested_format: OutputFormat) -> list[str]:
    if requested_format == OutputFormat.ALAC:
        return [
            "ffmpeg",
            "-y",
            "-i",
            input_path,
            "-c:a",
            "alac",
            output_path,
        ]

    if requested_format == OutputFormat.WAV:
        return [
            "ffmpeg",
            "-y",
            "-i",
            input_path,
            "-c:a",
            "pcm_s16le",
            output_path,
        ]

    raise ValueError(f"Unsupported output format: {requested_format}")


def convert_audio_file(input_path: str, output_path: str, requested_format: OutputFormat) -> str:
    if not Path(input_path).exists():
        raise FileNotFoundError(f"Input file does not exist: {input_path}")

    command = build_ffmpeg_command(input_path, output_path, requested_format)
    subprocess.run(command, check=True)

    if not validate_output_format(output_path, requested_format):
        raise ValueError(f"Conversion did not produce the expected {requested_format.value} file")

    return output_path
