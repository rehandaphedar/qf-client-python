from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.post_v1_preferences_body_type_15_value import (
    PostV1PreferencesBodyType15Value,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PreferencesBodyType15")


@_attrs_define
class PostV1PreferencesBodyType15:
    """
    Attributes:
        value (Union[Unset, PostV1PreferencesBodyType15Value]):  Example: code_v1.
    """

    value: Union[Unset, PostV1PreferencesBodyType15Value] = UNSET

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
        value: Union[Unset, PostV1PreferencesBodyType15Value]
        if isinstance(_value, Unset):
            value = UNSET
        else:
            value = PostV1PreferencesBodyType15Value(_value)

        post_v1_preferences_body_type_15 = cls(
            value=value,
        )

        return post_v1_preferences_body_type_15
