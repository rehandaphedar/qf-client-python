from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1NotesNoteIdPublishResponse200Data")


@_attrs_define
class PostV1NotesNoteIdPublishResponse200Data:
    """Response object indicating the success of the note publishing operation and the optional post ID if successful.

    Example:
        {'success': True, 'postId': 123}

    Attributes:
        success (bool):
        post_id (Union[Unset, float]):
    """

    success: bool
    post_id: Union[Unset, float] = UNSET

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        post_id = self.post_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "success": success,
            }
        )
        if post_id is not UNSET:
            field_dict["postId"] = post_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        success = d.pop("success")

        post_id = d.pop("postId", UNSET)

        post_v1_notes_note_id_publish_response_200_data = cls(
            success=success,
            post_id=post_id,
        )

        return post_v1_notes_note_id_publish_response_200_data
