from enum import Enum


class PostV1CollectionsCollectionIdBookmarksAyahType(str, Enum):
    AYAH = "ayah"

    def __str__(self) -> str:
        return str(self.value)
