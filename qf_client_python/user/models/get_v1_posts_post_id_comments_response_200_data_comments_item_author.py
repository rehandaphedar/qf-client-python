from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetV1PostsPostIdCommentsResponse200DataCommentsItemAuthor")


@_attrs_define
class GetV1PostsPostIdCommentsResponse200DataCommentsItemAuthor:
    """Details about the author.

    Attributes:
        id (int): The id of the author of the comment. Example: 135.
        username (str): The username of the author of the comment. Example: amer.
        first_name (str): The first name of the author of the comment. Example: Amer.
        last_name (str): The first name of the author of the comment. Example: Abbas.
        display_name (str): The display name of the author of the comment. Example: A Abbas.
        verified (bool): Whether the comment's author has been verified. Example: True.
        profile_image (Union[None, str]): The profile image of the author of the comment. Will be `null` if it's empty
            Example: //s3.amazonaws.com/qreflect-bucket/events/banner/en/avatars/15514/medium.png?1655384045.
        followed (bool): Whether the current user is following the author of the comment or not. Example: True.
    """

    id: int
    username: str
    first_name: str
    last_name: str
    display_name: str
    verified: bool
    profile_image: Union[None, str]
    followed: bool

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        username = self.username

        first_name = self.first_name

        last_name = self.last_name

        display_name = self.display_name

        verified = self.verified

        profile_image: Union[None, str]
        profile_image = self.profile_image

        followed = self.followed

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "username": username,
                "firstName": first_name,
                "lastName": last_name,
                "displayName": display_name,
                "verified": verified,
                "profileImage": profile_image,
                "followed": followed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        username = d.pop("username")

        first_name = d.pop("firstName")

        last_name = d.pop("lastName")

        display_name = d.pop("displayName")

        verified = d.pop("verified")

        def _parse_profile_image(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        profile_image = _parse_profile_image(d.pop("profileImage"))

        followed = d.pop("followed")

        get_v1_posts_post_id_comments_response_200_data_comments_item_author = cls(
            id=id,
            username=username,
            first_name=first_name,
            last_name=last_name,
            display_name=display_name,
            verified=verified,
            profile_image=profile_image,
            followed=followed,
        )

        return get_v1_posts_post_id_comments_response_200_data_comments_item_author
