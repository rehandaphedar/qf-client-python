from enum import Enum


class DeleteV1CollectionsCollectionIdResponse200DataMessage(str, Enum):
    COLLECTION_DELETED = "collection deleted"

    def __str__(self) -> str:
        return str(self.value)
