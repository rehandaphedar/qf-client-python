from enum import Enum


class PostV1PreferencesBulkBodyReadingReadingPreference(str, Enum):
    READING = "reading"
    TRANSLATION = "translation"

    def __str__(self) -> str:
        return str(self.value)
