from enum import Enum


class GetV1StreaksCurrentStreakDaysType(str, Enum):
    QURAN = "QURAN"

    def __str__(self) -> str:
        return str(self.value)
