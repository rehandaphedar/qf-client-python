from enum import Enum


class PostV1CommentsResponse200DataMessage(str, Enum):
    COMMENT_CREATED_SUCCESSFULLY = "Comment created successfully"

    def __str__(self) -> str:
        return str(self.value)
