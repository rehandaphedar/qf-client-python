from enum import Enum


class GetV1PostsResponse200DataPostsItemRoomPostStatus(str, Enum):
    AS_ROOM = "as_room"
    ONLY_MEMBERS = "only_members"
    PUBLICLY = "publicly"

    def __str__(self) -> str:
        return str(self.value)
