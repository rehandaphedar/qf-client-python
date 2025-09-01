from enum import Enum


class GetV1GroupsGroupIdResponse200DataRoomType(str, Enum):
    GROUP = "group"
    PAGE = "page"

    def __str__(self) -> str:
        return str(self.value)
