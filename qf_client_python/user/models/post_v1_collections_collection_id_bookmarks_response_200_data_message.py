from enum import Enum


class PostV1CollectionsCollectionIdBookmarksResponse200DataMessage(str, Enum):
    COLLECTION_BOOKMARK_ADDED = "collection bookmark added"

    def __str__(self) -> str:
        return str(self.value)
