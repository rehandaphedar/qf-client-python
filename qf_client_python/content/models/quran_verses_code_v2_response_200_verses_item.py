from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="QuranVersesCodeV2Response200VersesItem")


@_attrs_define
class QuranVersesCodeV2Response200VersesItem:
    """
    Attributes:
        code_v2 (str): Glyph codes for v2
        v2_page (int): Madani Mushaf page number. You can use `v2_page` to generate css and font faces for QCF page
            font.
        id (Union[Unset, int]):
        verse_key (Union[Unset, str]):
    """

    code_v2: str
    v2_page: int
    id: Union[Unset, int] = UNSET
    verse_key: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code_v2 = self.code_v2

        v2_page = self.v2_page

        id = self.id

        verse_key = self.verse_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code_v2": code_v2,
                "v2_page": v2_page,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if verse_key is not UNSET:
            field_dict["verse_key"] = verse_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code_v2 = d.pop("code_v2")

        v2_page = d.pop("v2_page")

        id = d.pop("id", UNSET)

        verse_key = d.pop("verse_key", UNSET)

        quran_verses_code_v2_response_200_verses_item = cls(
            code_v2=code_v2,
            v2_page=v2_page,
            id=id,
            verse_key=verse_key,
        )

        quran_verses_code_v2_response_200_verses_item.additional_properties = d
        return quran_verses_code_v2_response_200_verses_item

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
