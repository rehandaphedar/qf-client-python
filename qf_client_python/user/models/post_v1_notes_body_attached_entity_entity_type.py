from enum import Enum


class PostV1NotesBodyAttachedEntityEntityType(str, Enum):
    REFLECTION = "reflection"

    def __str__(self) -> str:
        return str(self.value)
