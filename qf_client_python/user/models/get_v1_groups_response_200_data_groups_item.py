from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_v1_groups_response_200_data_groups_item_room_type import (
    GetV1GroupsResponse200DataGroupsItemRoomType,
)

T = TypeVar("T", bound="GetV1GroupsResponse200DataGroupsItem")


@_attrs_define
class GetV1GroupsResponse200DataGroupsItem:
    """
    Attributes:
        id (int): The id of the room. Example: 123.
        name (str): The name of the room. Example: My Halaqa.
        description (str): The description of the room. Example: This is our Halaqa's group..
        public (bool): Whether the group is public or not.
        active (bool): Whether the group is active or not. Example: True.
        verified (bool): Whether the group is verified or not. Will be `true` if it's a page. Example: True.
        subdomain (str): The subdomain of the page. Will be empty when it is a group. Example: my-page.
        room_type (GetV1GroupsResponse200DataGroupsItemRoomType): The type of the group Example: page.
        group (str): The group slug. Will be empty when it is a page. Example: my-halaqa.
        avatar (str): The avatar of the group. Example: /avatars/original/missing.png.
        link (str): The link of the group/page. Will contain only the base domain when it is a page. Example:
            https://quranreflect.com/groups/my-room123.
        members_count (int): The number of members. Example: 5.
        posts_count (int): The number of posts.
        current_user_is_admin (bool): Whether the current user is an admin or not. Example: True.
    """

    id: int
    name: str
    description: str
    public: bool
    active: bool
    verified: bool
    subdomain: str
    room_type: GetV1GroupsResponse200DataGroupsItemRoomType
    group: str
    avatar: str
    link: str
    members_count: int
    posts_count: int
    current_user_is_admin: bool

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description = self.description

        public = self.public

        active = self.active

        verified = self.verified

        subdomain = self.subdomain

        room_type = self.room_type.value

        group = self.group

        avatar = self.avatar

        link = self.link

        members_count = self.members_count

        posts_count = self.posts_count

        current_user_is_admin = self.current_user_is_admin

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "public": public,
                "active": active,
                "verified": verified,
                "subdomain": subdomain,
                "roomType": room_type,
                "group": group,
                "avatar": avatar,
                "link": link,
                "membersCount": members_count,
                "postsCount": posts_count,
                "currentUserIsAdmin": current_user_is_admin,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        description = d.pop("description")

        public = d.pop("public")

        active = d.pop("active")

        verified = d.pop("verified")

        subdomain = d.pop("subdomain")

        room_type = GetV1GroupsResponse200DataGroupsItemRoomType(d.pop("roomType"))

        group = d.pop("group")

        avatar = d.pop("avatar")

        link = d.pop("link")

        members_count = d.pop("membersCount")

        posts_count = d.pop("postsCount")

        current_user_is_admin = d.pop("currentUserIsAdmin")

        get_v1_groups_response_200_data_groups_item = cls(
            id=id,
            name=name,
            description=description,
            public=public,
            active=active,
            verified=verified,
            subdomain=subdomain,
            room_type=room_type,
            group=group,
            avatar=avatar,
            link=link,
            members_count=members_count,
            posts_count=posts_count,
            current_user_is_admin=current_user_is_admin,
        )

        return get_v1_groups_response_200_data_groups_item
