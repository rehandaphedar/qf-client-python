from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.post_v1_preferences_body_type_11_value import (
    PostV1PreferencesBodyType11Value,
)

T = TypeVar("T", bound="PostV1PreferencesBodyType11")


@_attrs_define
class PostV1PreferencesBodyType11:
    """
    Attributes:
        value (PostV1PreferencesBodyType11Value):  Example: play-audio.
    """

    value: PostV1PreferencesBodyType11Value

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
        value = PostV1PreferencesBodyType11Value(d.pop("value"))

        post_v1_preferences_body_type_11 = cls(
            value=value,
        )

        return post_v1_preferences_body_type_11
