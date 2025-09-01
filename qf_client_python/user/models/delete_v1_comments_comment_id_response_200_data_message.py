from enum import Enum


class DeleteV1CommentsCommentIdResponse200DataMessage(str, Enum):
    COMMENT_WAS_REMOVED_SUCCESSFULLY = "Comment was removed successfully"

    def __str__(self) -> str:
        return str(self.value)
