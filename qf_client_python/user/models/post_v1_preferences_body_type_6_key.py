from enum import Enum


class PostV1PreferencesBodyType6Key(str, Enum):
    LANGUAGE = "language"

    def __str__(self) -> str:
        return str(self.value)
