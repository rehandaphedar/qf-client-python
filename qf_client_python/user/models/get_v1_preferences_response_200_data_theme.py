from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.get_v1_preferences_response_200_data_theme_type import (
    GetV1PreferencesResponse200DataThemeType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1PreferencesResponse200DataTheme")


@_attrs_define
class GetV1PreferencesResponse200DataTheme:
    """
    Attributes:
        type_ (Union[Unset, GetV1PreferencesResponse200DataThemeType]):  Example: auto.
    """

    type_: Union[Unset, GetV1PreferencesResponse200DataThemeType] = UNSET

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
        type_: Union[Unset, GetV1PreferencesResponse200DataThemeType]
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = GetV1PreferencesResponse200DataThemeType(_type_)

        get_v1_preferences_response_200_data_theme = cls(
            type_=type_,
        )

        return get_v1_preferences_response_200_data_theme
