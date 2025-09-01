from enum import Enum


class PostV1PreferencesBodyType4Key(str, Enum):
    SELECTEDTAFSIRS = "selectedTafsirs"

    def __str__(self) -> str:
        return str(self.value)
