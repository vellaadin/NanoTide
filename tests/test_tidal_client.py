from nanotide.tidal_client import TidalTrack


def test_tidal_track_model():
    track = TidalTrack(track_id="123", title="A Song", artist="Artist", album="Album")

    assert track.track_id == "123"
    assert track.title == "A Song"
    assert track.artist == "Artist"
    assert track.album == "Album"
