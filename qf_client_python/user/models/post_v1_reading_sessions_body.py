from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PostV1ReadingSessionsBody")


@_attrs_define
class PostV1ReadingSessionsBody:
    """
    Attributes:
        chapter_number (int): The Surah number to be added to reading session.
        verse_number (int): The Ayah number to be added to reading session.
    """

    chapter_number: int
    verse_number: int

    def to_dict(self) -> dict[str, Any]:
        chapter_number = self.chapter_number

        verse_number = self.verse_number

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "chapterNumber": chapter_number,
                "verseNumber": verse_number,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        chapter_number = d.pop("chapterNumber")

        verse_number = d.pop("verseNumber")

        post_v1_reading_sessions_body = cls(
            chapter_number=chapter_number,
            verse_number=verse_number,
        )

        return post_v1_reading_sessions_body
