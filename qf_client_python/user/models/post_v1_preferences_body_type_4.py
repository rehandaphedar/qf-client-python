from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.post_v1_preferences_body_type_4_key import PostV1PreferencesBodyType4Key
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PreferencesBodyType4")


@_attrs_define
class PostV1PreferencesBodyType4:
    """
    Attributes:
        key (Union[Unset, PostV1PreferencesBodyType4Key]):
    """

    key: Union[Unset, PostV1PreferencesBodyType4Key] = UNSET

    def to_dict(self) -> dict[str, Any]:
        key: Union[Unset, str] = UNSET
        if not isinstance(self.key, Unset):
            key = self.key.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if key is not UNSET:
            field_dict["key"] = key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _key = d.pop("key", UNSET)
        key: Union[Unset, PostV1PreferencesBodyType4Key]
        if isinstance(_key, Unset):
            key = UNSET
        else:
            key = PostV1PreferencesBodyType4Key(_key)

        post_v1_preferences_body_type_4 = cls(
            key=key,
        )

        return post_v1_preferences_body_type_4
