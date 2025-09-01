from enum import Enum


class PostV1PreferencesBulkBodyReadingWordByWordDisplayItem(str, Enum):
    INLINE = "inline"
    TOOLTIP = "tooltip"

    def __str__(self) -> str:
        return str(self.value)
