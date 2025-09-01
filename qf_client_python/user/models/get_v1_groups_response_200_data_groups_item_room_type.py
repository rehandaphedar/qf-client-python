from enum import Enum


class GetV1GroupsResponse200DataGroupsItemRoomType(str, Enum):
    GROUP = "group"
    PAGE = "page"

    def __str__(self) -> str:
        return str(self.value)
