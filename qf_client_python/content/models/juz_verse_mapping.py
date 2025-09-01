from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JuzVerseMapping")


@_attrs_define
class JuzVerseMapping:
    """Mapping of surah and range of ayah each juz has.

    verse_mapping: {"1: "1-7", "2": "1-141"}

    means this juz has 1-7 ayah of first surah, then 1-141 ayah of second surah.

        Attributes:
            field_1 (Union[Unset, str]):
            field_2 (Union[Unset, str]):
    """

    field_1: Union[Unset, str] = UNSET
    field_2: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_1 = self.field_1

        field_2 = self.field_2

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_1 is not UNSET:
            field_dict["1"] = field_1
        if field_2 is not UNSET:
            field_dict["2"] = field_2

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field_1 = d.pop("1", UNSET)

        field_2 = d.pop("2", UNSET)

        juz_verse_mapping = cls(
            field_1=field_1,
            field_2=field_2,
        )

        juz_verse_mapping.additional_properties = d
        return juz_verse_mapping

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
