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
    from ..models.get_v1_notes_by_verse_verse_key_response_200_data_item import (
        GetV1NotesByVerseVerseKeyResponse200DataItem,
    )
    from ..models.get_v1_notes_by_verse_verse_key_response_200_pagination import (
        GetV1NotesByVerseVerseKeyResponse200Pagination,
    )


T = TypeVar("T", bound="GetV1NotesByVerseVerseKeyResponse200")


@_attrs_define
class GetV1NotesByVerseVerseKeyResponse200:
    """
    Attributes:
        success (Union[Unset, bool]):  Example: True.
        data (Union[Unset, list['GetV1NotesByVerseVerseKeyResponse200DataItem']]):
        pagination (Union[Unset, GetV1NotesByVerseVerseKeyResponse200Pagination]):
    """

    success: Union[Unset, bool] = UNSET
    data: Union[Unset, list["GetV1NotesByVerseVerseKeyResponse200DataItem"]] = UNSET
    pagination: Union[Unset, "GetV1NotesByVerseVerseKeyResponse200Pagination"] = UNSET

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        data: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        pagination: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if success is not UNSET:
            field_dict["success"] = success
        if data is not UNSET:
            field_dict["data"] = data
        if pagination is not UNSET:
            field_dict["pagination"] = pagination

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_notes_by_verse_verse_key_response_200_data_item import (
            GetV1NotesByVerseVerseKeyResponse200DataItem,
        )
        from ..models.get_v1_notes_by_verse_verse_key_response_200_pagination import (
            GetV1NotesByVerseVerseKeyResponse200Pagination,
        )

        d = dict(src_dict)
        success = d.pop("success", UNSET)

        data = []
        _data = d.pop("data", UNSET)
        for data_item_data in _data or []:
            data_item = GetV1NotesByVerseVerseKeyResponse200DataItem.from_dict(
                data_item_data
            )

            data.append(data_item)

        _pagination = d.pop("pagination", UNSET)
        pagination: Union[Unset, GetV1NotesByVerseVerseKeyResponse200Pagination]
        if isinstance(_pagination, Unset):
            pagination = UNSET
        else:
            pagination = GetV1NotesByVerseVerseKeyResponse200Pagination.from_dict(
                _pagination
            )

        get_v1_notes_by_verse_verse_key_response_200 = cls(
            success=success,
            data=data,
            pagination=pagination,
        )

        return get_v1_notes_by_verse_verse_key_response_200
