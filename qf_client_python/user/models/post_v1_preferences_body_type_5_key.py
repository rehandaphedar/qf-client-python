from enum import Enum


class PostV1PreferencesBodyType5Key(str, Enum):
    ENABLEAUTOSCROLLING = "enableAutoScrolling"
    PLAYBACKRATE = "playbackRate"
    RECITER = "reciter"
    REPEATSETTINGS = "repeatSettings"
    SHOWTOOLTIPWHENPLAYINGAUDIO = "showTooltipWhenPlayingAudio"

    def __str__(self) -> str:
        return str(self.value)
