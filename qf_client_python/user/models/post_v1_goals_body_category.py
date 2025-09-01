from enum import Enum


class PostV1GoalsBodyCategory(str, Enum):
    COURSE = "COURSE"
    QURAN = "QURAN"
    QURAN_READING_PROGRAM = "QURAN_READING_PROGRAM"

    def __str__(self) -> str:
        return str(self.value)
