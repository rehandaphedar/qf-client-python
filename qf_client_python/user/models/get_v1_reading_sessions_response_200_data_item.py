import datetime
from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1ReadingSessionsResponse200DataItem")


@_attrs_define
class GetV1ReadingSessionsResponse200DataItem:
    """
    Attributes:
        id (str):  Example: cmeswvfm5000ed2949sbdfdfc.
        updated_at (datetime.datetime):  Example: 2023-01-21T07:28:13.023Z.
        chapter_number (Union[Unset, int]):  Example: 1.
        verse_number (Union[Unset, int]):  Example: 5.
    """

    id: str
    updated_at: datetime.datetime
    chapter_number: Union[Unset, int] = UNSET
    verse_number: Union[Unset, int] = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        updated_at = self.updated_at.isoformat()

        chapter_number = self.chapter_number

        verse_number = self.verse_number

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "updatedAt": updated_at,
            }
        )
        if chapter_number is not UNSET:
            field_dict["chapterNumber"] = chapter_number
        if verse_number is not UNSET:
            field_dict["verseNumber"] = verse_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        updated_at = isoparse(d.pop("updatedAt"))

        chapter_number = d.pop("chapterNumber", UNSET)

        verse_number = d.pop("verseNumber", UNSET)

        get_v1_reading_sessions_response_200_data_item = cls(
            id=id,
            updated_at=updated_at,
            chapter_number=chapter_number,
            verse_number=verse_number,
        )

        return get_v1_reading_sessions_response_200_data_item
