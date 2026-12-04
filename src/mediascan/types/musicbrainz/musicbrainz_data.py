from dataclasses import dataclass

from dataclass_wizard.v0 import YAMLWizard
from dataclass_wizard.v0.enums import LetterCase

from .musicbrainz_recording import MusicBrainzRecording


@dataclass
class MusicBrainzData(YAMLWizard, key_transform=LetterCase.CAMEL):
    recordings: list[MusicBrainzRecording]
