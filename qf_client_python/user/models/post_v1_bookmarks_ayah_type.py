from enum import Enum


class PostV1BookmarksAyahType(str, Enum):
    AYAH = "ayah"

    def __str__(self) -> str:
        return str(self.value)
