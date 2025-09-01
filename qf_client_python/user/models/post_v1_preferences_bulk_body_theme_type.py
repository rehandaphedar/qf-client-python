from enum import Enum


class PostV1PreferencesBulkBodyThemeType(str, Enum):
    AUTO = "auto"
    DARK = "dark"
    LIGHT = "light"
    SEPIA = "sepia"

    def __str__(self) -> str:
        return str(self.value)
