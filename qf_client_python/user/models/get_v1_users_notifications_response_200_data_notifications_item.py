from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetV1UsersNotificationsResponse200DataNotificationsItem")


@_attrs_define
class GetV1UsersNotificationsResponse200DataNotificationsItem:
    """
    Attributes:
        id (int): The notification Id. Example: 6446043.
        body (str): The notification body. Might contain HTML. Example: <span class='colored'>Mohammad Elshinawy</span>
            added a new reflection..
        avatar_url (str): The Avatar url of the user the notification is related to. Example:
            //s3.amazonaws.com/qreflect-bucket/events/banner/en/avatars/80/medium.png?1590842297.
        created_at (str): The creation date of the notification. Example: 2023-02-18T16:43:19.000Z.
        post_url (str): The post URL the notification is related to. Example: https://quranreflect.com/posts/17052.
    """

    id: int
    body: str
    avatar_url: str
    created_at: str
    post_url: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        body = self.body

        avatar_url = self.avatar_url

        created_at = self.created_at

        post_url = self.post_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "body": body,
                "avatarUrl": avatar_url,
                "createdAt": created_at,
                "postUrl": post_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        body = d.pop("body")

        avatar_url = d.pop("avatarUrl")

        created_at = d.pop("createdAt")

        post_url = d.pop("postUrl")

        get_v1_users_notifications_response_200_data_notifications_item = cls(
            id=id,
            body=body,
            avatar_url=avatar_url,
            created_at=created_at,
            post_url=post_url,
        )

        return get_v1_users_notifications_response_200_data_notifications_item
