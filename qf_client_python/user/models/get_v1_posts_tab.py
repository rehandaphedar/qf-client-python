from enum import Enum


class GetV1PostsTab(str, Enum):
    DRAFT = "draft"
    FAVORITE = "favorite"
    FEED = "feed"
    FOLLOWING = "following"
    MOST_POPULAR = "most_popular"
    NEWEST = "newest"
    ONLY_ROOM_MEMBERS = "only_room_members"
    PUBLIC = "public"

    def __str__(self) -> str:
        return str(self.value)
