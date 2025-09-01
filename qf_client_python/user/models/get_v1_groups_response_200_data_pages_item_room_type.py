from enum import Enum


class GetV1GroupsResponse200DataPagesItemRoomType(str, Enum):
    GROUP = "group"
    PAGE = "page"

    def __str__(self) -> str:
        return str(self.value)
