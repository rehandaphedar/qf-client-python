from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PutV1UsersProfileBody")


@_attrs_define
class PutV1UsersProfileBody:
    """
    Attributes:
        first_name (str): The first name of the user. Example: Amer.
        last_name (str): The last name of the user. Example: Abbas.
    """

    first_name: str
    last_name: str

    def to_dict(self) -> dict[str, Any]:
        first_name = self.first_name

        last_name = self.last_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "firstName": first_name,
                "lastName": last_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        first_name = d.pop("firstName")

        last_name = d.pop("lastName")

        put_v1_users_profile_body = cls(
            first_name=first_name,
            last_name=last_name,
        )

        return put_v1_users_profile_body
