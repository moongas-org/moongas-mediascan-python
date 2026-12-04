from dataclasses import dataclass

from dataclass_wizard.v0 import YAMLWizard
from dataclass_wizard.v0.enums import LetterCase

from mediascan.types.musicbrainz.musicbrainz_recording import MusicBrainzRecording


@dataclass
class MediaFileAcoustIDResult(YAMLWizard, key_transform=LetterCase.CAMEL):
    id: str  # AcoustID result ID
    recordings: list[MusicBrainzRecording]
    score: float


@dataclass
class MediaFileAcoustIDData(YAMLWizard, key_transform=LetterCase.CAMEL):
    """MediaFileAcoustIDData represents a response from the AcoustID API."""

    results: list[MediaFileAcoustIDResult]
    status: str
