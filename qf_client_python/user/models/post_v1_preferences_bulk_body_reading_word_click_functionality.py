from enum import Enum


class PostV1PreferencesBulkBodyReadingWordClickFunctionality(str, Enum):
    NO_AUDIO = "no-audio"
    PLAY_AUDIO = "play-audio"

    def __str__(self) -> str:
        return str(self.value)
