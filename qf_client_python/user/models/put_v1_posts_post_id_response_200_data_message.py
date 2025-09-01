from enum import Enum


class PutV1PostsPostIdResponse200DataMessage(str, Enum):
    POST_WAS_UPDATED_SUCCESSFULLY = "Post was updated successfully"

    def __str__(self) -> str:
        return str(self.value)
