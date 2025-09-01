from enum import Enum


class DeleteV1GoalsIdCategory(str, Enum):
    COURSE = "COURSE"
    QURAN = "QURAN"
    QURAN_READING_PROGRAM = "QURAN_READING_PROGRAM"

    def __str__(self) -> str:
        return str(self.value)
