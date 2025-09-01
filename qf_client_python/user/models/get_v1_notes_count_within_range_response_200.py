from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_v1_notes_count_within_range_response_200_data import (
        GetV1NotesCountWithinRangeResponse200Data,
    )


T = TypeVar("T", bound="GetV1NotesCountWithinRangeResponse200")


@_attrs_define
class GetV1NotesCountWithinRangeResponse200:
    """
    Attributes:
        success (Union[Unset, bool]):  Example: True.
        data (Union[Unset, GetV1NotesCountWithinRangeResponse200Data]): A map of verse keys to note counts, where each
            key is a verse key and each value is an integer count of notes. Example: {'1:2': 5, '1:3': 1, '1:4': 1}.
    """

    success: Union[Unset, bool] = UNSET
    data: Union[Unset, "GetV1NotesCountWithinRangeResponse200Data"] = UNSET

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        data: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if success is not UNSET:
            field_dict["success"] = success
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_notes_count_within_range_response_200_data import (
            GetV1NotesCountWithinRangeResponse200Data,
        )

        d = dict(src_dict)
        success = d.pop("success", UNSET)

        _data = d.pop("data", UNSET)
        data: Union[Unset, GetV1NotesCountWithinRangeResponse200Data]
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = GetV1NotesCountWithinRangeResponse200Data.from_dict(_data)

        get_v1_notes_count_within_range_response_200 = cls(
            success=success,
            data=data,
        )

        return get_v1_notes_count_within_range_response_200
