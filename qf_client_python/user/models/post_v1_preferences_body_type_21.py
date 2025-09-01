from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PreferencesBodyType21")


@_attrs_define
class PostV1PreferencesBodyType21:
    """
    Attributes:
        value (Union[Unset, float]):  Example: 1.
    """

    value: Union[Unset, float] = UNSET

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

        post_v1_preferences_body_type_21 = cls(
            value=value,
        )

        return post_v1_preferences_body_type_21
