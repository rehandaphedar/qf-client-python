from enum import Enum


class PutV1GoalsIdBodyCategory(str, Enum):
    COURSE = "COURSE"
    QURAN = "QURAN"
    QURAN_READING_PROGRAM = "QURAN_READING_PROGRAM"

    def __str__(self) -> str:
        return str(self.value)
