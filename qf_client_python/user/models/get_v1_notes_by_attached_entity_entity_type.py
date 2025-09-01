from enum import Enum


class GetV1NotesByAttachedEntityEntityType(str, Enum):
    REFLECTION = "reflection"

    def __str__(self) -> str:
        return str(self.value)
