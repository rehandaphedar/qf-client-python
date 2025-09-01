from enum import Enum


class GetV1PreferencesResponse200DataReadingWordByWordDisplayItem(str, Enum):
    INLINE = "inline"
    TOOLTIP = "tooltip"

    def __str__(self) -> str:
        return str(self.value)
