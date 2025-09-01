from enum import Enum


class GetV1PostsFiltersTagsOperation(str, Enum):
    AND = "AND"
    OR = "OR"

    def __str__(self) -> str:
        return str(self.value)
