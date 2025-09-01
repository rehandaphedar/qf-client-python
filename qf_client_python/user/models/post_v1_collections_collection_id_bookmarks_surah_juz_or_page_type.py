from enum import Enum


class PostV1CollectionsCollectionIdBookmarksSurahJuzOrPageType(str, Enum):
    JUZ = "juz"
    PAGE = "page"
    SURAH = "surah"

    def __str__(self) -> str:
        return str(self.value)
