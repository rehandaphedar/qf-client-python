from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PutV1GroupsGroupIdRemoveUserBody")


@_attrs_define
class PutV1GroupsGroupIdRemoveUserBody:
    """
    Attributes:
        user_id (int): The ID of the user being removed from group. Example: 153.
    """

    user_id: int

    def to_dict(self) -> dict[str, Any]:
        user_id = self.user_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "userId": user_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_id = d.pop("userId")

        put_v1_groups_group_id_remove_user_body = cls(
            user_id=user_id,
        )

        return put_v1_groups_group_id_remove_user_body
