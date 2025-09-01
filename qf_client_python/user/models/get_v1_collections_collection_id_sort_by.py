from enum import Enum


class GetV1CollectionsCollectionIdSortBy(str, Enum):
    RECENTLYADDED = "recentlyAdded"
    VERSEKEY = "verseKey"

    def __str__(self) -> str:
        return str(self.value)
