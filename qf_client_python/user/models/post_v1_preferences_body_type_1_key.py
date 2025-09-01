from enum import Enum


class PostV1PreferencesBodyType1Key(str, Enum):
    ISREADINGBYREVELATIONORDER = "isReadingByRevelationOrder"
    READINGPREFERENCE = "readingPreference"
    SELECTEDWORDBYWORDLOCALE = "selectedWordByWordLocale"
    WORDBYWORDCONTENTTYPE = "wordByWordContentType"
    WORDBYWORDDISPLAY = "wordByWordDisplay"
    WORDCLICKFUNCTIONALITY = "wordClickFunctionality"

    def __str__(self) -> str:
        return str(self.value)
