from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1UsersUsernameToggleFollowResponse200Data")


@_attrs_define
class PostV1UsersUsernameToggleFollowResponse200Data:
    """
    Attributes:
        followed (Union[Unset, bool]): Whether the user is now followed or not.
    """

    followed: Union[Unset, bool] = UNSET

    def to_dict(self) -> dict[str, Any]:
        followed = self.followed

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if followed is not UNSET:
            field_dict["followed"] = followed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        followed = d.pop("followed", UNSET)

        post_v1_users_username_toggle_follow_response_200_data = cls(
            followed=followed,
        )

        return post_v1_users_username_toggle_follow_response_200_data
