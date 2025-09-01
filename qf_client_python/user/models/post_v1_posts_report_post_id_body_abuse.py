from enum import Enum


class PostV1PostsReportPostIdBodyAbuse(str, Enum):
    INAPPROPRIATE_CONTENT = "Inappropriate content"
    OFFENSIVE_LANGUAGE = "Offensive language"
    OTHER = "Other"

    def __str__(self) -> str:
        return str(self.value)
