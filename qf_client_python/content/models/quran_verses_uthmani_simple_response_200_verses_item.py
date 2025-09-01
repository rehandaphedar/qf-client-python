from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="QuranVersesUthmaniSimpleResponse200VersesItem")


@_attrs_define
class QuranVersesUthmaniSimpleResponse200VersesItem:
    """
    Attributes:
        id (Union[Unset, int]):
        verse_key (Union[Unset, str]):
        text_uthmani_simple (Union[Unset, str]):
    """

    id: Union[Unset, int] = UNSET
    verse_key: Union[Unset, str] = UNSET
    text_uthmani_simple: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        verse_key = self.verse_key

        text_uthmani_simple = self.text_uthmani_simple

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if verse_key is not UNSET:
            field_dict["verse_key"] = verse_key
        if text_uthmani_simple is not UNSET:
            field_dict["text_uthmani_simple"] = text_uthmani_simple

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        verse_key = d.pop("verse_key", UNSET)

        text_uthmani_simple = d.pop("text_uthmani_simple", UNSET)

        quran_verses_uthmani_simple_response_200_verses_item = cls(
            id=id,
            verse_key=verse_key,
            text_uthmani_simple=text_uthmani_simple,
        )

        quran_verses_uthmani_simple_response_200_verses_item.additional_properties = d
        return quran_verses_uthmani_simple_response_200_verses_item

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
