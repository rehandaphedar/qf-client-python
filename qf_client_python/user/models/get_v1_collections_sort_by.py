from enum import Enum


class GetV1CollectionsSortBy(str, Enum):
    ALPHABETICAL = "alphabetical"
    RECENTLYUPDATED = "recentlyUpdated"

    def __str__(self) -> str:
        return str(self.value)
