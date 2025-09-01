from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PreferencesBodyType12")


@_attrs_define
class PostV1PreferencesBodyType12:
    """
    Attributes:
        value (Union[Unset, bool]):  Example: True.
    """

    value: Union[Unset, bool] = UNSET

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value", UNSET)

        post_v1_preferences_body_type_12 = cls(
            value=value,
        )

        return post_v1_preferences_body_type_12
