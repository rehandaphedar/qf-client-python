from enum import Enum


class GetV1PreferencesResponse200DataReadingWordByWordContentTypeItem(str, Enum):
    TRANSLATION = "translation"
    TRANSLITERATION = "transliteration"

    def __str__(self) -> str:
        return str(self.value)
