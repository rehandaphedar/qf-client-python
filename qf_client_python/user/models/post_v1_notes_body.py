from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.post_v1_notes_body_attached_entity import (
        PostV1NotesBodyAttachedEntity,
    )


T = TypeVar("T", bound="PostV1NotesBody")


@_attrs_define
class PostV1NotesBody:
    """
    Attributes:
        body (str): The main content of the note, must be between the specified minimum and maximum length. Example:
            This is a sample note body..
        save_to_qr (bool): Indicates whether the note should be saved to the QuranReflect. Example: True.
        attached_entity (Union[Unset, PostV1NotesBodyAttachedEntity]):
        ranges (Union[Unset, list[str]]): An array of verse ranges associated with the note. Example: ['2:255-2:257'].
    """

    body: str
    save_to_qr: bool
    attached_entity: Union[Unset, "PostV1NotesBodyAttachedEntity"] = UNSET
    ranges: Union[Unset, list[str]] = UNSET

    def to_dict(self) -> dict[str, Any]:
        body = self.body

        save_to_qr = self.save_to_qr

        attached_entity: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.attached_entity, Unset):
            attached_entity = self.attached_entity.to_dict()

        ranges: Union[Unset, list[str]] = UNSET
        if not isinstance(self.ranges, Unset):
            ranges = self.ranges

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "body": body,
                "saveToQR": save_to_qr,
            }
        )
        if attached_entity is not UNSET:
            field_dict["attachedEntity"] = attached_entity
        if ranges is not UNSET:
            field_dict["ranges"] = ranges

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_v1_notes_body_attached_entity import (
            PostV1NotesBodyAttachedEntity,
        )

        d = dict(src_dict)
        body = d.pop("body")

        save_to_qr = d.pop("saveToQR")

        _attached_entity = d.pop("attachedEntity", UNSET)
        attached_entity: Union[Unset, PostV1NotesBodyAttachedEntity]
        if isinstance(_attached_entity, Unset):
            attached_entity = UNSET
        else:
            attached_entity = PostV1NotesBodyAttachedEntity.from_dict(_attached_entity)

        ranges = cast(list[str], d.pop("ranges", UNSET))

        post_v1_notes_body = cls(
            body=body,
            save_to_qr=save_to_qr,
            attached_entity=attached_entity,
            ranges=ranges,
        )

        return post_v1_notes_body
