from enum import Enum


class GetV1StreaksStatus(str, Enum):
    ACTIVE = "ACTIVE"
    BROKEN = "BROKEN"

    def __str__(self) -> str:
        return str(self.value)
