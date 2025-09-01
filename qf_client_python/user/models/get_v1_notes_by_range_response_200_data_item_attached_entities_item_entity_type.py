from enum import Enum


class GetV1NotesByRangeResponse200DataItemAttachedEntitiesItemEntityType(str, Enum):
    REFLECTION = "reflection"

    def __str__(self) -> str:
        return str(self.value)
