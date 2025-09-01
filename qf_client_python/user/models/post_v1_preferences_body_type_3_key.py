from enum import Enum


class PostV1PreferencesBodyType3Key(str, Enum):
    SELECTEDTRANSLATIONS = "selectedTranslations"

    def __str__(self) -> str:
        return str(self.value)
