from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.post_v1_preferences_body_type_10_value import (
    PostV1PreferencesBodyType10Value,
)

T = TypeVar("T", bound="PostV1PreferencesBodyType10")


@_attrs_define
class PostV1PreferencesBodyType10:
    """
    Attributes:
        value (PostV1PreferencesBodyType10Value):  Example: en.
    """

    value: PostV1PreferencesBodyType10Value

    def to_dict(self) -> dict[str, Any]:
        value = self.value.value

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
        value = PostV1PreferencesBodyType10Value(d.pop("value"))

        post_v1_preferences_body_type_10 = cls(
            value=value,
        )

        return post_v1_preferences_body_type_10
