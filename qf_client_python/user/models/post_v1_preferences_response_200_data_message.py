from enum import Enum


class PostV1PreferencesResponse200DataMessage(str, Enum):
    PREFERENCE_UPDATED = "preference updated"

    def __str__(self) -> str:
        return str(self.value)
