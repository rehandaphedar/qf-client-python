from enum import Enum


class PreferenceReadingWordClickFunctionality(str, Enum):
    NO_AUDIO = "no-audio"
    PLAY_AUDIO = "play-audio"

    def __str__(self) -> str:
        return str(self.value)
