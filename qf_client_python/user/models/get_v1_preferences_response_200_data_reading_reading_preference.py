from enum import Enum


class GetV1PreferencesResponse200DataReadingReadingPreference(str, Enum):
    READING = "reading"
    TRANSLATION = "translation"

    def __str__(self) -> str:
        return str(self.value)
