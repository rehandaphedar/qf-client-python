from enum import Enum


class PostV1PreferencesBodyType2Key(str, Enum):
    MUSHAFLINES = "mushafLines"
    QURANFONT = "quranFont"
    QURANTEXTFONTSCALE = "quranTextFontScale"
    TAFSIRFONTSCALE = "tafsirFontScale"
    TRANSLATIONFONTSCALE = "translationFontScale"
    WORDBYWORDFONTSCALE = "wordByWordFontScale"

    def __str__(self) -> str:
        return str(self.value)
