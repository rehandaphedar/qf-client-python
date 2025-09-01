from enum import Enum


class GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoalType(str, Enum):
    LESSON = "LESSON"
    QURAN = "QURAN"
    QURAN_READING_PROGRAM = "QURAN_READING_PROGRAM"

    def __str__(self) -> str:
        return str(self.value)
