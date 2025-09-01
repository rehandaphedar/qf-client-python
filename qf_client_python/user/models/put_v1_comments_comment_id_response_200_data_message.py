from enum import Enum


class PutV1CommentsCommentIdResponse200DataMessage(str, Enum):
    COMMENT_WAS_UPDATED_SUCCESSFULLY = "Comment was updated successfully"

    def __str__(self) -> str:
        return str(self.value)
