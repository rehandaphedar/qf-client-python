from enum import Enum


class PostV1PreferencesBodyType0Key(str, Enum):
    TYPE = "type"

    def __str__(self) -> str:
        return str(self.value)
