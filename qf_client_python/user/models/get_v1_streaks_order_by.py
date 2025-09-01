from enum import Enum


class GetV1StreaksOrderBy(str, Enum):
    DAYS = "days"
    STARTDATE = "startDate"

    def __str__(self) -> str:
        return str(self.value)
