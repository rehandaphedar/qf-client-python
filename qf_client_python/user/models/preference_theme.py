from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.preference_theme_type import PreferenceThemeType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PreferenceTheme")


@_attrs_define
class PreferenceTheme:
    """
    Attributes:
        type_ (Union[Unset, PreferenceThemeType]):  Example: auto.
    """

    type_: Union[Unset, PreferenceThemeType] = UNSET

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
        type_: Union[Unset, PreferenceThemeType]
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = PreferenceThemeType(_type_)

        preference_theme = cls(
            type_=type_,
        )

        return preference_theme
