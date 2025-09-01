from enum import Enum


class GetV1GoalsGetTodaysPlanType(str, Enum):
    COURSE = "COURSE"
    QURAN_PAGES = "QURAN_PAGES"
    QURAN_RANGE = "QURAN_RANGE"
    QURAN_READING_PROGRAM = "QURAN_READING_PROGRAM"
    QURAN_TIME = "QURAN_TIME"

    def __str__(self) -> str:
        return str(self.value)
