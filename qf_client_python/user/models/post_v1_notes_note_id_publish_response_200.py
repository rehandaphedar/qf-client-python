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
    from ..models.post_v1_notes_note_id_publish_response_200_data import (
        PostV1NotesNoteIdPublishResponse200Data,
    )


T = TypeVar("T", bound="PostV1NotesNoteIdPublishResponse200")


@_attrs_define
class PostV1NotesNoteIdPublishResponse200:
    """
    Attributes:
        success (Union[Unset, bool]):  Example: True.
        data (Union[Unset, PostV1NotesNoteIdPublishResponse200Data]): Response object indicating the success of the note
            publishing operation and the optional post ID if successful. Example: {'success': True, 'postId': 123}.
    """

    success: Union[Unset, bool] = UNSET
    data: Union[Unset, "PostV1NotesNoteIdPublishResponse200Data"] = UNSET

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
        from ..models.post_v1_notes_note_id_publish_response_200_data import (
            PostV1NotesNoteIdPublishResponse200Data,
        )

        d = dict(src_dict)
        success = d.pop("success", UNSET)

        _data = d.pop("data", UNSET)
        data: Union[Unset, PostV1NotesNoteIdPublishResponse200Data]
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = PostV1NotesNoteIdPublishResponse200Data.from_dict(_data)

        post_v1_notes_note_id_publish_response_200 = cls(
            success=success,
            data=data,
        )

        return post_v1_notes_note_id_publish_response_200
