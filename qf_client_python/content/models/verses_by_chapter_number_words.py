from enum import Enum


class VersesByChapterNumberWords(str, Enum):
    FALSE = "false"
    TRUE = "true"

    def __str__(self) -> str:
        return str(self.value)
