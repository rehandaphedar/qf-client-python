from enum import Enum


class PostV1NotesResponse200DataAttachedEntitiesItemEntityType(str, Enum):
    REFLECTION = "reflection"

    def __str__(self) -> str:
        return str(self.value)
