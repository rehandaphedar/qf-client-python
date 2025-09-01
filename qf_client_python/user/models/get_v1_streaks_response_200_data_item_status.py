from enum import Enum


class GetV1StreaksResponse200DataItemStatus(str, Enum):
    ACTIVE = "ACTIVE"
    BROKEN = "BROKEN"

    def __str__(self) -> str:
        return str(self.value)
