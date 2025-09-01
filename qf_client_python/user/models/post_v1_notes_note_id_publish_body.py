from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1NotesNoteIdPublishBody")


@_attrs_define
class PostV1NotesNoteIdPublishBody:
    """
    Attributes:
        body (str): The main content of the note, must be between the specified minimum and maximum length. Example:
            This is a sample note body..
        ranges (Union[Unset, list[str]]): An array of verse ranges associated with the note. Example: ['2:112-2:115'].
    """

    body: str
    ranges: Union[Unset, list[str]] = UNSET

    def to_dict(self) -> dict[str, Any]:
        body = self.body

        ranges: Union[Unset, list[str]] = UNSET
        if not isinstance(self.ranges, Unset):
            ranges = self.ranges

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "body": body,
            }
        )
        if ranges is not UNSET:
            field_dict["ranges"] = ranges

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        body = d.pop("body")

        ranges = cast(list[str], d.pop("ranges", UNSET))

        post_v1_notes_note_id_publish_body = cls(
            body=body,
            ranges=ranges,
        )

        return post_v1_notes_note_id_publish_body
