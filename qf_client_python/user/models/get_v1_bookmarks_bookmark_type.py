from enum import Enum


class GetV1BookmarksBookmarkType(str, Enum):
    AYAH = "ayah"
    JUZ = "juz"
    PAGE = "page"
    SURAH = "surah"

    def __str__(self) -> str:
        return str(self.value)
