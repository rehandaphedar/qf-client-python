from enum import Enum


class PreferenceReadingWordByWordContentTypeItem(str, Enum):
    TRANSLATION = "translation"
    TRANSLITERATION = "transliteration"

    def __str__(self) -> str:
        return str(self.value)
