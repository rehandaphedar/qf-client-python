from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.post_v1_notes_body_attached_entity_entity_type import (
    PostV1NotesBodyAttachedEntityEntityType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.post_v1_notes_body_attached_entity_entity_metadata import (
        PostV1NotesBodyAttachedEntityEntityMetadata,
    )


T = TypeVar("T", bound="PostV1NotesBodyAttachedEntity")


@_attrs_define
class PostV1NotesBodyAttachedEntity:
    """
    Attributes:
        entity_id (str): The unique identifier for the attached entity. Example: entity123.
        entity_type (PostV1NotesBodyAttachedEntityEntityType): The type of the attached entity, must be one of the
            predefined NoteEntityType values. Example: reflection.
        entity_metadata (Union[Unset, PostV1NotesBodyAttachedEntityEntityMetadata]): Additional metadata for the
            attached entity. Example: {'key': 'value'}.
    """

    entity_id: str
    entity_type: PostV1NotesBodyAttachedEntityEntityType
    entity_metadata: Union[Unset, "PostV1NotesBodyAttachedEntityEntityMetadata"] = UNSET

    def to_dict(self) -> dict[str, Any]:
        entity_id = self.entity_id

        entity_type = self.entity_type.value

        entity_metadata: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.entity_metadata, Unset):
            entity_metadata = self.entity_metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "entityId": entity_id,
                "entityType": entity_type,
            }
        )
        if entity_metadata is not UNSET:
            field_dict["entityMetadata"] = entity_metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_v1_notes_body_attached_entity_entity_metadata import (
            PostV1NotesBodyAttachedEntityEntityMetadata,
        )

        d = dict(src_dict)
        entity_id = d.pop("entityId")

        entity_type = PostV1NotesBodyAttachedEntityEntityType(d.pop("entityType"))

        _entity_metadata = d.pop("entityMetadata", UNSET)
        entity_metadata: Union[Unset, PostV1NotesBodyAttachedEntityEntityMetadata]
        if isinstance(_entity_metadata, Unset):
            entity_metadata = UNSET
        else:
            entity_metadata = PostV1NotesBodyAttachedEntityEntityMetadata.from_dict(
                _entity_metadata
            )

        post_v1_notes_body_attached_entity = cls(
            entity_id=entity_id,
            entity_type=entity_type,
            entity_metadata=entity_metadata,
        )

        return post_v1_notes_body_attached_entity
