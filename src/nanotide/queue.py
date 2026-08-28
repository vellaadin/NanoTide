from __future__ import annotations

from dataclasses import dataclass, field
from typing import List


@dataclass(frozen=True)
class Selection:
    track_id: str
    title: str
    album: str
    artist: str


class DownloadQueue:
    def __init__(self) -> None:
        self.items: List[Selection] = []
        self._seen_ids: set[str] = set()

    def add_selection(self, selection: Selection) -> None:
        if selection.track_id in self._seen_ids:
            return
        self.items.append(selection)
        self._seen_ids.add(selection.track_id)

    def remove_selection(self, track_id: str) -> None:
        for idx, item in enumerate(self.items):
            if item.track_id == track_id:
                del self.items[idx]
                self._seen_ids.discard(track_id)
                return

    def clear(self) -> None:
        self.items.clear()
        self._seen_ids.clear()
