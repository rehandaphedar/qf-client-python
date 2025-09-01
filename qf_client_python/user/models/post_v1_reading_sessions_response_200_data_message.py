from enum import Enum


class PostV1ReadingSessionsResponse200DataMessage(str, Enum):
    READING_SESSION_CREATED = "reading session created"

    def __str__(self) -> str:
        return str(self.value)
