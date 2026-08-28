from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from tidalapi import Session


@dataclass(frozen=True)
class TidalTrack:
    track_id: str
    title: str
    artist: str
    album: str


class TidalClient:
    def __init__(self) -> None:
        self.session = Session()
        self._user: Any | None = None

    def login_oauth(self, callback: Any = print) -> bool:
        self.session.login_oauth_simple(callback)
        self._user = self.session.get_user()
        return self.session.check_login()

    @property
    def is_logged_in(self) -> bool:
        return self.session.check_login()

    def load_user_library(self) -> dict[str, list[Any]]:
        if not self.is_logged_in:
            raise RuntimeError("Not logged in to Tidal.")

        user = self.session.get_user()
        playlists = user.playlist_and_favorite_playlists()

        library: dict[str, list[Any]] = {
            "playlists": [],
            "tracks": [],
        }

        for playlist in playlists:
            library["playlists"].append({
                "id": playlist.id,
                "name": playlist.name,
                "type": "playlist",
            })
            for track in getattr(playlist, "tracks", []) or []:
                library["tracks"].append(
                    TidalTrack(
                        track_id=str(track.id),
                        title=track.name,
                        artist=getattr(getattr(track, "artist", None), "name", "Unknown artist"),
                        album=getattr(getattr(track, "album", None), "name", "Unknown album"),
                    )
                )

        return library
