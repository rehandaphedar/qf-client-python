from enum import Enum


class PostV1PostsReportPostIdResponse200DataMessage(str, Enum):
    POST_WAS_REPORTED_SUCCESSFULLY = "Post was reported successfully"

    def __str__(self) -> str:
        return str(self.value)
