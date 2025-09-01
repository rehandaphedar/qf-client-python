from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PutV1GroupsGroupIdInviteUserBody")


@_attrs_define
class PutV1GroupsGroupIdInviteUserBody:
    """Invite user by `userId` or `email`. Only one of them should be passed.

    Attributes:
        user_id (Union[Unset, int]): The ID of the user being invited to group. Example: 153.
        email (Union[Unset, str]): The email of the user being invited to group. Example: amer@quran.com.
    """

    user_id: Union[Unset, int] = UNSET
    email: Union[Unset, str] = UNSET

    def to_dict(self) -> dict[str, Any]:
        user_id = self.user_id

        email = self.email

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if email is not UNSET:
            field_dict["email"] = email

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_id = d.pop("userId", UNSET)

        email = d.pop("email", UNSET)

        put_v1_groups_group_id_invite_user_body = cls(
            user_id=user_id,
            email=email,
        )

        return put_v1_groups_group_id_invite_user_body
