from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VersesByRubElHizbNumberResponse200VerseTranslation")


@_attrs_define
class VersesByRubElHizbNumberResponse200VerseTranslation:
    """
    Example:
        {'resource_id': 131, 'resource_name': 'Dr. Mustafa Khattab, the Clear Quran', 'id': 903958, 'text': 'In the Name
            of Allah—the Most Compassionate, Most Merciful.', 'verse_id': 1, 'language_id': 38, 'language_name': 'english',
            'verse_key': '1:1', 'chapter_id': 1, 'verse_number': 1, 'juz_number': 1, 'hizb_number': 1, 'rub_number': 1,
            'page_number': 1}

    Attributes:
        resource_id (int):
        text (str): Text of the translation, text could have HTML tags for formatting and footnotes.
        resource_name (Union[Unset, str]):
        id (Union[Unset, int]):
        verse_id (Union[Unset, int]):
        language_id (Union[Unset, int]):
        language_name (Union[Unset, str]):
        verse_key (Union[Unset, str]):
        chapter_id (Union[Unset, int]):
        verse_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
    """

    resource_id: int
    text: str
    resource_name: Union[Unset, str] = UNSET
    id: Union[Unset, int] = UNSET
    verse_id: Union[Unset, int] = UNSET
    language_id: Union[Unset, int] = UNSET
    language_name: Union[Unset, str] = UNSET
    verse_key: Union[Unset, str] = UNSET
    chapter_id: Union[Unset, int] = UNSET
    verse_number: Union[Unset, int] = UNSET
    juz_number: Union[Unset, int] = UNSET
    hizb_number: Union[Unset, int] = UNSET
    rub_number: Union[Unset, int] = UNSET
    page_number: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource_id = self.resource_id

        text = self.text

        resource_name = self.resource_name

        id = self.id

        verse_id = self.verse_id

        language_id = self.language_id

        language_name = self.language_name

        verse_key = self.verse_key

        chapter_id = self.chapter_id

        verse_number = self.verse_number

        juz_number = self.juz_number

        hizb_number = self.hizb_number

        rub_number = self.rub_number

        page_number = self.page_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "resource_id": resource_id,
                "text": text,
            }
        )
        if resource_name is not UNSET:
            field_dict["resource_name"] = resource_name
        if id is not UNSET:
            field_dict["id"] = id
        if verse_id is not UNSET:
            field_dict["verse_id"] = verse_id
        if language_id is not UNSET:
            field_dict["language_id"] = language_id
        if language_name is not UNSET:
            field_dict["language_name"] = language_name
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
        if rub_number is not UNSET:
            field_dict["rub_number"] = rub_number
        if page_number is not UNSET:
            field_dict["page_number"] = page_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        resource_id = d.pop("resource_id")

        text = d.pop("text")

        resource_name = d.pop("resource_name", UNSET)

        id = d.pop("id", UNSET)

        verse_id = d.pop("verse_id", UNSET)

        language_id = d.pop("language_id", UNSET)

        language_name = d.pop("language_name", UNSET)

        verse_key = d.pop("verse_key", UNSET)

        chapter_id = d.pop("chapter_id", UNSET)

        verse_number = d.pop("verse_number", UNSET)

        juz_number = d.pop("juz_number", UNSET)

        hizb_number = d.pop("hizb_number", UNSET)

        rub_number = d.pop("rub_number", UNSET)

        page_number = d.pop("page_number", UNSET)

        verses_by_rub_el_hizb_number_response_200_verse_translation = cls(
            resource_id=resource_id,
            text=text,
            resource_name=resource_name,
            id=id,
            verse_id=verse_id,
            language_id=language_id,
            language_name=language_name,
            verse_key=verse_key,
            chapter_id=chapter_id,
            verse_number=verse_number,
            juz_number=juz_number,
            hizb_number=hizb_number,
            rub_number=rub_number,
            page_number=page_number,
        )

        verses_by_rub_el_hizb_number_response_200_verse_translation.additional_properties = d
        return verses_by_rub_el_hizb_number_response_200_verse_translation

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
