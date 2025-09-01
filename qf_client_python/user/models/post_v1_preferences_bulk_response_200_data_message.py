from enum import Enum


class PostV1PreferencesBulkResponse200DataMessage(str, Enum):
    PREFERENCES_UPDATED = "preferences updated"

    def __str__(self) -> str:
        return str(self.value)
