from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.post_v1_preferences_body_type_2_key import PostV1PreferencesBodyType2Key
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PreferencesBodyType2")


@_attrs_define
class PostV1PreferencesBodyType2:
    """
    Attributes:
        key (Union[Unset, PostV1PreferencesBodyType2Key]):
    """

    key: Union[Unset, PostV1PreferencesBodyType2Key] = UNSET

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
        key: Union[Unset, PostV1PreferencesBodyType2Key]
        if isinstance(_key, Unset):
            key = UNSET
        else:
            key = PostV1PreferencesBodyType2Key(_key)

        post_v1_preferences_body_type_2 = cls(
            key=key,
        )

        return post_v1_preferences_body_type_2
