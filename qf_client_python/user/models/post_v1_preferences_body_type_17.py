from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PostV1PreferencesBodyType17")


@_attrs_define
class PostV1PreferencesBodyType17:
    """
    Attributes:
        value (int):  Example: 3.
    """

    value: int

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        post_v1_preferences_body_type_17 = cls(
            value=value,
        )

        return post_v1_preferences_body_type_17
