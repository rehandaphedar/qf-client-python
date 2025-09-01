from enum import Enum


class PostV1PreferencesBodyType13ValueItem(str, Enum):
    TRANSLATION = "translation"
    TRANSLITERATION = "transliteration"

    def __str__(self) -> str:
        return str(self.value)
