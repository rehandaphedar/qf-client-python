from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PreferenceTranslations")


@_attrs_define
class PreferenceTranslations:
    """
    Attributes:
        selected_translations (Union[Unset, list[int]]):
    """

    selected_translations: Union[Unset, list[int]] = UNSET

    def to_dict(self) -> dict[str, Any]:
        selected_translations: Union[Unset, list[int]] = UNSET
        if not isinstance(self.selected_translations, Unset):
            selected_translations = self.selected_translations

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if selected_translations is not UNSET:
            field_dict["selectedTranslations"] = selected_translations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        selected_translations = cast(list[int], d.pop("selectedTranslations", UNSET))

        preference_translations = cls(
            selected_translations=selected_translations,
        )

        return preference_translations
