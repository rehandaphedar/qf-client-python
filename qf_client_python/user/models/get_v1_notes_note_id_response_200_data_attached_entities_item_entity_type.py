from enum import Enum


class GetV1NotesNoteIdResponse200DataAttachedEntitiesItemEntityType(str, Enum):
    REFLECTION = "reflection"

    def __str__(self) -> str:
        return str(self.value)
