from enum import Enum


class PreferenceReadingWordByWordDisplayItem(str, Enum):
    INLINE = "inline"
    TOOLTIP = "tooltip"

    def __str__(self) -> str:
        return str(self.value)
