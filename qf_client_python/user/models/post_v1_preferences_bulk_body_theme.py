from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.post_v1_preferences_bulk_body_theme_type import (
    PostV1PreferencesBulkBodyThemeType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PreferencesBulkBodyTheme")


@_attrs_define
class PostV1PreferencesBulkBodyTheme:
    """
    Attributes:
        type_ (Union[Unset, PostV1PreferencesBulkBodyThemeType]):  Example: auto.
    """

    type_: Union[Unset, PostV1PreferencesBulkBodyThemeType] = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_: Union[Unset, str] = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: Union[Unset, PostV1PreferencesBulkBodyThemeType]
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = PostV1PreferencesBulkBodyThemeType(_type_)

        post_v1_preferences_bulk_body_theme = cls(
            type_=type_,
        )

        return post_v1_preferences_bulk_body_theme
