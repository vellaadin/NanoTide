from __future__ import annotations

from pathlib import Path


class iPodTransfer:
    def __init__(self, destination: str | Path) -> None:
        self.destination = Path(destination)

    def ensure_target(self) -> Path:
        self.destination.mkdir(parents=True, exist_ok=True)
        return self.destination

    def copy_file(self, source: str | Path) -> Path:
        source_path = Path(source)
        if not source_path.exists():
            raise FileNotFoundError(f"Source file not found: {source_path}")

        target_dir = self.ensure_target()
        target_path = target_dir / source_path.name
        target_path.write_bytes(source_path.read_bytes())
        return target_path
