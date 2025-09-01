from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.post_v1_preferences_body_type_7_value import (
    PostV1PreferencesBodyType7Value,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PreferencesBodyType7")


@_attrs_define
class PostV1PreferencesBodyType7:
    """
    Attributes:
        value (Union[Unset, PostV1PreferencesBodyType7Value]):
    """

    value: Union[Unset, PostV1PreferencesBodyType7Value] = UNSET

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
        value: Union[Unset, PostV1PreferencesBodyType7Value]
        if isinstance(_value, Unset):
            value = UNSET
        else:
            value = PostV1PreferencesBodyType7Value(_value)

        post_v1_preferences_body_type_7 = cls(
            value=value,
        )

        return post_v1_preferences_body_type_7
