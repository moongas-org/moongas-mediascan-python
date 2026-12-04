from dataclasses import fields
from typing import Any

import pytest
import yaml

from mediascan.types.mediafile.mediafile_data import MediaFileData
from mediascan.types.track.track_id_data import TrackIdData
from mediascan.types.track.track_yaml_file import TrackYamlFile


@pytest.mark.parametrize("media_entries", [None, []])
def test_track_optional_mediafiles(media_entries: list[MediaFileData] | None) -> None:
    track = TrackYamlFile.from_yaml(
        "trackData: {title: Example, artist: Artist, albumartist: Artist, album: Album, genre: Rock, year: 2026}"
    )
    assert track.mediafile_data is None
    track.mediafile_data = media_entries
    assert TrackYamlFile.from_yaml(track.to_yaml()).mediafile_data == media_entries


def test_partial_and_complete_mediafiles_round_trip() -> None:
    partial: dict[str, Any] = {
        "fpcalcData": {"duration": 123.5, "fingerprint": "abc123"},
        "acoustidData": {
            "results": [
                {
                    "id": "result",
                    "recordings": ["recording"],
                    "score": 0.98,
                }
            ],
            "status": "ok",
        },
    }
    complete: dict[str, Any] = {
        "path": "/music/example.flac",
        "size": 123456,
        "format": "FLAC",
        "title": "Example",
        "artist": "Artist",
        "albumartist": "Artist",
        "album": "Album",
        "genre": "Rock",
        "year": 2026,
        "duration": 124,
    }
    payload: dict[str, Any] = {
        "trackData": {
            key: complete[key]
            for key in ("title", "artist", "albumartist", "album", "genre", "year")
        },
        "mediaFileData": [partial, complete],
        "trackIdData": {
            "musicBrainzData": {
                "recordings": [{"id": "recording", "isrcs": ["USSM10027739"]}]
            },
            "streamingData": [
                {
                    "streamingService": "spotify",
                    "trackUrl": "https://open.spotify.com/track/example",
                    "trackId": "example",
                    "apiData": None,
                }
            ],
        },
    }
    track = TrackYamlFile.from_yaml(yaml.safe_dump(payload))
    assert track.mediafile_data is not None
    fingerprinted, tagged = track.mediafile_data
    assert isinstance(fingerprinted, MediaFileData)
    assert fingerprinted.path is None
    assert fingerprinted.fpcalc_data is not None
    assert fingerprinted.fpcalc_data.fingerprint == "abc123"
    assert fingerprinted.acoustid_data is not None
    assert fingerprinted.acoustid_data.results[0].recordings == ["recording"]
    assert track.track_id_data is not None
    assert track.track_id_data.musicbrainz_data is not None
    assert track.track_id_data.musicbrainz_data.recordings[0].isrcs == ["USSM10027739"]
    assert tagged.path == complete["path"]
    assert tagged.size == complete["size"]
    assert tagged.duration == complete["duration"]
    assert tagged.fpcalc_data is None
    assert tagged.acoustid_data is None
    serialized = yaml.safe_load(track.to_yaml())
    assert "fpcalcData" not in serialized["trackIdData"]
    assert "acoustidData" not in serialized["trackIdData"]
    assert serialized["mediaFileData"][0]["fpcalcData"] == partial["fpcalcData"]
    assert TrackYamlFile.from_yaml(track.to_yaml()) == track


def test_track_id_data_only_contains_streaming_fields() -> None:
    assert [field.name for field in fields(TrackIdData)] == [
        "musicbrainz_data",
        "streaming_data",
    ]
