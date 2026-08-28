import pytest

from nanotide.converter import OutputFormat, build_ffmpeg_command, validate_output_format


@pytest.mark.parametrize(
    "filename, fmt, expected",
    [
        ("song.m4a", OutputFormat.ALAC, True),
        ("song.wav", OutputFormat.WAV, True),
        ("song.mp3", OutputFormat.ALAC, False),
        ("song.aac", OutputFormat.WAV, False),
    ],
)
def test_validate_output_format(filename, fmt, expected):
    assert validate_output_format(filename, fmt) is expected


def test_build_ffmpeg_command_uses_lossless_formats():
    cmd = build_ffmpeg_command("input.mp3", "output.m4a", OutputFormat.ALAC)
    assert "-c:a" in cmd
    assert "alac" in cmd
    assert "output.m4a" in cmd

    wav_cmd = build_ffmpeg_command("input.mp3", "output.wav", OutputFormat.WAV)
    assert "-c:a" in wav_cmd
    assert "pcm_s16le" in wav_cmd
    assert "output.wav" in wav_cmd
