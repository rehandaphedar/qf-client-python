from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PreferencesBulkBodyTafsirs")


@_attrs_define
class PostV1PreferencesBulkBodyTafsirs:
    """
    Attributes:
        selected_tafsirs (Union[Unset, list[str]]):
    """

    selected_tafsirs: Union[Unset, list[str]] = UNSET

    def to_dict(self) -> dict[str, Any]:
        selected_tafsirs: Union[Unset, list[str]] = UNSET
        if not isinstance(self.selected_tafsirs, Unset):
            selected_tafsirs = self.selected_tafsirs

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if selected_tafsirs is not UNSET:
            field_dict["selectedTafsirs"] = selected_tafsirs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        selected_tafsirs = cast(list[str], d.pop("selectedTafsirs", UNSET))

        post_v1_preferences_bulk_body_tafsirs = cls(
            selected_tafsirs=selected_tafsirs,
        )

        return post_v1_preferences_bulk_body_tafsirs
