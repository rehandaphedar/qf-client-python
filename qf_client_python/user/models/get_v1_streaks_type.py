from enum import Enum


class GetV1StreaksType(str, Enum):
    QURAN = "QURAN"

    def __str__(self) -> str:
        return str(self.value)
