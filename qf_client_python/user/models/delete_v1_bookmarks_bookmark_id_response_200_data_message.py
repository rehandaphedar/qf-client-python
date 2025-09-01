from enum import Enum


class DeleteV1BookmarksBookmarkIdResponse200DataMessage(str, Enum):
    BOOKMARK_DELETED = "bookmark deleted"

    def __str__(self) -> str:
        return str(self.value)
