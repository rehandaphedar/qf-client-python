from enum import Enum


class PostV1PostsResponse200DataMessage(str, Enum):
    POST_CREATED_SUCCESSFULLY = "Post created successfully"

    def __str__(self) -> str:
        return str(self.value)
