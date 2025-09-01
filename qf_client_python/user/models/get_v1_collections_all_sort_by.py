from enum import Enum


class GetV1CollectionsAllSortBy(str, Enum):
    RECENTLYADDED = "recentlyAdded"
    VERSEKEY = "verseKey"

    def __str__(self) -> str:
        return str(self.value)
