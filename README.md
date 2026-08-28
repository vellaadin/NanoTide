# NanoTide

NanoTide is a Python desktop application for exporting audio from a user's own Tidal library to a lossless audio format, then transferring the final files to an iPod Nano 7th-gen-compatible target folder.

## What it does

- Logs in to the user's Tidal account via the supported OAuth session flow
- Browses the user's library items such as albums, playlists, and tracks
- Lets the user choose one or more tracks from their account
- Downloads the chosen tracks via the user-authorized workflow
- Converts the output to either ALAC or WAV
- Copies the finalized files to a target folder or mounted iPod transfer directory

## Prerequisites

Install FFmpeg on the machine before using the conversion step:

```bash
ffmpeg -version
```

The app is intended for personal, account-scoped Tidal media the user is already entitled to access. It does not bypass Tidal access controls, DRM, or licensing restrictions.

## Important legality and safety note

This project is designed for personal, account-scoped access to audio the user already owns or has authorized access to under Tidal's terms. The app should never be used to bypass DRM, licensing restrictions, or Tidal's access controls. It should only work with tracks the user is already entitled to access within their own account.

## Supported output formats

The app enforces a strict lossless workflow:

- ALAC: preferred default for iPod compatibility
- WAV: PCM output option for explicit lossless transfer

The app will reject non-lossless output such as MP3, AAC, or any other lossy codec.

## Local development

This project supports Python 3.9+.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
pytest
python -m nanotide.app
```

## Project layout

- `src/nanotide/app.py` — GUI entry point
- `src/nanotide/queue.py` — track queue and user selections
- `src/nanotide/converter.py` — output validation and FFmpeg conversion helpers
- `src/nanotide/ipod_transfer.py` — transfer logic for an iPod Nano-compatible target
- `tests/` — validation and queue behavior tests

## Future work

The current implementation is intentionally structured as a solid desktop app skeleton. The next iteration will add a real Tidal library client adapter and the final transfer logic for a mounted iPod Nano volume.
