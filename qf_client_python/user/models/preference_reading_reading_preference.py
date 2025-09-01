from enum import Enum


class PreferenceReadingReadingPreference(str, Enum):
    READING = "reading"
    TRANSLATION = "translation"

    def __str__(self) -> str:
        return str(self.value)
