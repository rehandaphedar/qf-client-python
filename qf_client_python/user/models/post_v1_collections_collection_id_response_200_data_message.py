from enum import Enum


class PostV1CollectionsCollectionIdResponse200DataMessage(str, Enum):
    COLLECTION_RENAMED = "collection renamed"

    def __str__(self) -> str:
        return str(self.value)
