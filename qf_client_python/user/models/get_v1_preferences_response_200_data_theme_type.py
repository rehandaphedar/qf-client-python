from enum import Enum


class GetV1PreferencesResponse200DataThemeType(str, Enum):
    AUTO = "auto"
    DARK = "dark"
    LIGHT = "light"
    SEPIA = "sepia"

    def __str__(self) -> str:
        return str(self.value)
