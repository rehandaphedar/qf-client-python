from enum import Enum


class PatchV1NotesNoteIdResponse200DataAttachedEntitiesItemEntityType(str, Enum):
    REFLECTION = "reflection"

    def __str__(self) -> str:
        return str(self.value)
