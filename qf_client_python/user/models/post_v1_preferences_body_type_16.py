from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.post_v1_preferences_body_type_16_value import (
    PostV1PreferencesBodyType16Value,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PreferencesBodyType16")


@_attrs_define
class PostV1PreferencesBodyType16:
    """
    Attributes:
        value (Union[Unset, PostV1PreferencesBodyType16Value]):  Example: 16_lines.
    """

    value: Union[Unset, PostV1PreferencesBodyType16Value] = UNSET

    def to_dict(self) -> dict[str, Any]:
        value: Union[Unset, str] = UNSET
        if not isinstance(self.value, Unset):
            value = self.value.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _value = d.pop("value", UNSET)
        value: Union[Unset, PostV1PreferencesBodyType16Value]
        if isinstance(_value, Unset):
            value = UNSET
        else:
            value = PostV1PreferencesBodyType16Value(_value)

        post_v1_preferences_body_type_16 = cls(
            value=value,
        )

        return post_v1_preferences_body_type_16
