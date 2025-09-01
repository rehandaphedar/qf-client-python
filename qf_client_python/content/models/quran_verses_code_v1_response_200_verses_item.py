from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="QuranVersesCodeV1Response200VersesItem")


@_attrs_define
class QuranVersesCodeV1Response200VersesItem:
    """
    Attributes:
        id (Union[Unset, int]):
        verse_key (Union[Unset, str]):
        code_v1 (Union[Unset, str]): Glyph codes for v1
        v1_page (Union[Unset, int]): Madani Mushaf page number. You can use `v1_page` to generate css and font faces for
            QCF page font.
    """

    id: Union[Unset, int] = UNSET
    verse_key: Union[Unset, str] = UNSET
    code_v1: Union[Unset, str] = UNSET
    v1_page: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        verse_key = self.verse_key

        code_v1 = self.code_v1

        v1_page = self.v1_page

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if verse_key is not UNSET:
            field_dict["verse_key"] = verse_key
        if code_v1 is not UNSET:
            field_dict["code_v1"] = code_v1
        if v1_page is not UNSET:
            field_dict["v1_page"] = v1_page

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        verse_key = d.pop("verse_key", UNSET)

        code_v1 = d.pop("code_v1", UNSET)

        v1_page = d.pop("v1_page", UNSET)

        quran_verses_code_v1_response_200_verses_item = cls(
            id=id,
            verse_key=verse_key,
            code_v1=code_v1,
            v1_page=v1_page,
        )

        quran_verses_code_v1_response_200_verses_item.additional_properties = d
        return quran_verses_code_v1_response_200_verses_item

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
