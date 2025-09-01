from enum import Enum


class GetV1BookmarksType(str, Enum):
    AYAH = "ayah"
    JUZ = "juz"
    PAGE = "page"
    SURAH = "surah"

    def __str__(self) -> str:
        return str(self.value)
