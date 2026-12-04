from dataclasses import dataclass
from typing import Optional

from mediascan.types.musicbrainz.musicbrainz_data import MusicBrainzData

from .streaming.streaming_data import StreamingData

from dataclass_wizard.v0 import YAMLWizard, json_field
from dataclass_wizard.v0.enums import LetterCase


@dataclass
class TrackIdData(YAMLWizard, key_transform=LetterCase.CAMEL):
    """
    TrackIdData contains MusicBrainz and streaming identifiers for an abstract track.
    """

    musicbrainz_data: Optional[MusicBrainzData] = json_field(
        "musicBrainzData", all=True, default=None
    )
    streaming_data: Optional[list[StreamingData]] = None
