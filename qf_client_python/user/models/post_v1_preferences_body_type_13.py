from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
)

from attrs import define as _attrs_define

from ..models.post_v1_preferences_body_type_13_value_item import (
    PostV1PreferencesBodyType13ValueItem,
)

T = TypeVar("T", bound="PostV1PreferencesBodyType13")


@_attrs_define
class PostV1PreferencesBodyType13:
    """
    Attributes:
        value (list[PostV1PreferencesBodyType13ValueItem]):  Example: ['translation'].
    """

    value: list[PostV1PreferencesBodyType13ValueItem]

    def to_dict(self) -> dict[str, Any]:
        value = []
        for value_item_data in self.value:
            value_item = value_item_data.value
            value.append(value_item)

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
        value = []
        _value = d.pop("value")
        for value_item_data in _value:
            value_item = PostV1PreferencesBodyType13ValueItem(value_item_data)

            value.append(value_item)

        post_v1_preferences_body_type_13 = cls(
            value=value,
        )

        return post_v1_preferences_body_type_13
