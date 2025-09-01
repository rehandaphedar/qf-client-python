from enum import Enum


class DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200DataMessage(
    str, Enum
):
    COLLECTION_BOOKMARK_DELETED = "collection bookmark deleted"

    def __str__(self) -> str:
        return str(self.value)
