from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RubElHizbTafsirsResponse200Tafsir")


@_attrs_define
class RubElHizbTafsirsResponse200Tafsir:
    """
    Example:
        {'verse_id': 1, 'language_id': 38, 'text': "<p>Bismillah بِسْمِ اللَّـهِ is a verse of the Holy Qur'an</p>",
            'language_name': 'english', 'resource_name': 'Maarif-ul-Quran', 'verse_key': '1:1', 'chapter_id': 1,
            'verse_number': 1, 'juz_number': 1, 'hizb_number': 1, 'rub_number': 1, 'page_number': 1}

    Attributes:
        id (Union[Unset, int]):
        verse_id (Union[Unset, int]):
        language_id (Union[Unset, int]):
        text (Union[Unset, str]):
        language_name (Union[Unset, str]):
        resource_name (Union[Unset, str]):
        verse_key (Union[Unset, str]):
        chapter_id (Union[Unset, int]):
        verse_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_el_hizb_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
    """

    id: Union[Unset, int] = UNSET
    verse_id: Union[Unset, int] = UNSET
    language_id: Union[Unset, int] = UNSET
    text: Union[Unset, str] = UNSET
    language_name: Union[Unset, str] = UNSET
    resource_name: Union[Unset, str] = UNSET
    verse_key: Union[Unset, str] = UNSET
    chapter_id: Union[Unset, int] = UNSET
    verse_number: Union[Unset, int] = UNSET
    juz_number: Union[Unset, int] = UNSET
    hizb_number: Union[Unset, int] = UNSET
    rub_el_hizb_number: Union[Unset, int] = UNSET
    page_number: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        verse_id = self.verse_id

        language_id = self.language_id

        text = self.text

        language_name = self.language_name

        resource_name = self.resource_name

        verse_key = self.verse_key

        chapter_id = self.chapter_id

        verse_number = self.verse_number

        juz_number = self.juz_number

        hizb_number = self.hizb_number

        rub_el_hizb_number = self.rub_el_hizb_number

        page_number = self.page_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if verse_id is not UNSET:
            field_dict["verse_id"] = verse_id
        if language_id is not UNSET:
            field_dict["language_id"] = language_id
        if text is not UNSET:
            field_dict["text"] = text
        if language_name is not UNSET:
            field_dict["language_name"] = language_name
        if resource_name is not UNSET:
            field_dict["resource_name"] = resource_name
        if verse_key is not UNSET:
            field_dict["verse_key"] = verse_key
        if chapter_id is not UNSET:
            field_dict["chapter_id"] = chapter_id
        if verse_number is not UNSET:
            field_dict["verse_number"] = verse_number
        if juz_number is not UNSET:
            field_dict["juz_number"] = juz_number
        if hizb_number is not UNSET:
            field_dict["hizb_number"] = hizb_number
        if rub_el_hizb_number is not UNSET:
            field_dict["rub_el_hizb_number"] = rub_el_hizb_number
        if page_number is not UNSET:
            field_dict["page_number"] = page_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        verse_id = d.pop("verse_id", UNSET)

        language_id = d.pop("language_id", UNSET)

        text = d.pop("text", UNSET)

        language_name = d.pop("language_name", UNSET)

        resource_name = d.pop("resource_name", UNSET)

        verse_key = d.pop("verse_key", UNSET)

        chapter_id = d.pop("chapter_id", UNSET)

        verse_number = d.pop("verse_number", UNSET)

        juz_number = d.pop("juz_number", UNSET)

        hizb_number = d.pop("hizb_number", UNSET)

        rub_el_hizb_number = d.pop("rub_el_hizb_number", UNSET)

        page_number = d.pop("page_number", UNSET)

        rub_el_hizb_tafsirs_response_200_tafsir = cls(
            id=id,
            verse_id=verse_id,
            language_id=language_id,
            text=text,
            language_name=language_name,
            resource_name=resource_name,
            verse_key=verse_key,
            chapter_id=chapter_id,
            verse_number=verse_number,
            juz_number=juz_number,
            hizb_number=hizb_number,
            rub_el_hizb_number=rub_el_hizb_number,
            page_number=page_number,
        )

        rub_el_hizb_tafsirs_response_200_tafsir.additional_properties = d
        return rub_el_hizb_tafsirs_response_200_tafsir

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
