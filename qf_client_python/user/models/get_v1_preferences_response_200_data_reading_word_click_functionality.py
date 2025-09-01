from enum import Enum


class GetV1PreferencesResponse200DataReadingWordClickFunctionality(str, Enum):
    NO_AUDIO = "no-audio"
    PLAY_AUDIO = "play-audio"

    def __str__(self) -> str:
        return str(self.value)
