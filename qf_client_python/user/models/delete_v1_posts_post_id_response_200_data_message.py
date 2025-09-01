from enum import Enum


class DeleteV1PostsPostIdResponse200DataMessage(str, Enum):
    POST_WAS_REMOVED_SUCCESSFULLY = "Post was removed successfully"

    def __str__(self) -> str:
        return str(self.value)
