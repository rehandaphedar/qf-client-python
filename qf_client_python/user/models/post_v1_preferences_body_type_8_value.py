from enum import Enum


class PostV1PreferencesBodyType8Value(str, Enum):
    AUTO = "auto"
    DARK = "dark"
    LIGHT = "light"
    SEPIA = "sepia"

    def __str__(self) -> str:
        return str(self.value)
