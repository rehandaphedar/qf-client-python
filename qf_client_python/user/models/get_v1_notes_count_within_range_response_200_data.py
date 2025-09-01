from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetV1NotesCountWithinRangeResponse200Data")


@_attrs_define
class GetV1NotesCountWithinRangeResponse200Data:
    """A map of verse keys to note counts, where each key is a verse key and each value is an integer count of notes.

    Example:
        {'1:2': 5, '1:3': 1, '1:4': 1}

    """

    additional_properties: dict[str, int] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        get_v1_notes_count_within_range_response_200_data = cls()

        get_v1_notes_count_within_range_response_200_data.additional_properties = d
        return get_v1_notes_count_within_range_response_200_data

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> int:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: int) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
