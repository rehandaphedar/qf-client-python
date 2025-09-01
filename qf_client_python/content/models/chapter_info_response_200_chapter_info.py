from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChapterInfoResponse200ChapterInfo")


@_attrs_define
class ChapterInfoResponse200ChapterInfo:
    r"""
    Example:
        {'chapter_id': 1, 'text': '<h2>Name</h2>\n<p>This Surah is named Al-Fatihah because of its subject-matter.
            Fatihah is that which opens a subject or a book or any other thing. In other words, Al-Fatihah is a sort of
            preface.</p>...', 'short_text': 'This Surah is named Al-Fatihah because of its subject-matter. Fatihah is that
            which opens a subject or a book or any other thing. In other words, Al-Fatihah is a sort of preface.',
            'language_name': 'English', 'source': "Sayyid Abul Ala Maududi - Tafhim al-Qur'an - The Meaning of the Quran"}

    Attributes:
        chapter_id (float):
        text (str): Long text of chapter info, this could include html tags for formatting and styling.
        short_text (str):
        source (str): Name of the source, could be a book name or site name.
        language_name (Union[Unset, str]):
    """

    chapter_id: float
    text: str
    short_text: str
    source: str
    language_name: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chapter_id = self.chapter_id

        text = self.text

        short_text = self.short_text

        source = self.source

        language_name = self.language_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "chapter_id": chapter_id,
                "text": text,
                "short_text": short_text,
                "source": source,
            }
        )
        if language_name is not UNSET:
            field_dict["language_name"] = language_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        chapter_id = d.pop("chapter_id")

        text = d.pop("text")

        short_text = d.pop("short_text")

        source = d.pop("source")

        language_name = d.pop("language_name", UNSET)

        chapter_info_response_200_chapter_info = cls(
            chapter_id=chapter_id,
            text=text,
            short_text=short_text,
            source=source,
            language_name=language_name,
        )

        chapter_info_response_200_chapter_info.additional_properties = d
        return chapter_info_response_200_chapter_info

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
