from nanotide.queue import DownloadQueue, Selection


def test_queue_accepts_valid_tracks():
    queue = DownloadQueue()
    queue.add_selection(Selection(track_id="t1", title="Song 1", album="A", artist="B"))
    queue.add_selection(Selection(track_id="t2", title="Song 2", album="A", artist="B"))

    assert len(queue.items) == 2
    assert [item.track_id for item in queue.items] == ["t1", "t2"]


def test_queue_rejects_duplicate_track_ids():
    queue = DownloadQueue()
    queue.add_selection(Selection(track_id="t1", title="Song 1", album="A", artist="B"))

    duplicate = Selection(track_id="t1", title="Song 1", album="A", artist="B")
    queue.add_selection(duplicate)

    assert len(queue.items) == 1
