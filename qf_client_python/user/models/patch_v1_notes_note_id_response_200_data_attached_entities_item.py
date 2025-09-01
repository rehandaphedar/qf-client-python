from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.patch_v1_notes_note_id_response_200_data_attached_entities_item_entity_type import (
    PatchV1NotesNoteIdResponse200DataAttachedEntitiesItemEntityType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.patch_v1_notes_note_id_response_200_data_attached_entities_item_entity_metadata import (
        PatchV1NotesNoteIdResponse200DataAttachedEntitiesItemEntityMetadata,
    )


T = TypeVar("T", bound="PatchV1NotesNoteIdResponse200DataAttachedEntitiesItem")


@_attrs_define
class PatchV1NotesNoteIdResponse200DataAttachedEntitiesItem:
    """
    Attributes:
        entity_id (str): The unique identifier for the attached entity. Example: entity123.
        entity_type (PatchV1NotesNoteIdResponse200DataAttachedEntitiesItemEntityType): The type of the attached entity,
            must be one of the predefined NoteEntityType values. Example: reflection.
        entity_metadata (Union[Unset, PatchV1NotesNoteIdResponse200DataAttachedEntitiesItemEntityMetadata]): Additional
            metadata for the attached entity. Example: {'key': 'value'}.
    """

    entity_id: str
    entity_type: PatchV1NotesNoteIdResponse200DataAttachedEntitiesItemEntityType
    entity_metadata: Union[
        Unset, "PatchV1NotesNoteIdResponse200DataAttachedEntitiesItemEntityMetadata"
    ] = UNSET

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
        from ..models.patch_v1_notes_note_id_response_200_data_attached_entities_item_entity_metadata import (
            PatchV1NotesNoteIdResponse200DataAttachedEntitiesItemEntityMetadata,
        )

        d = dict(src_dict)
        entity_id = d.pop("entityId")

        entity_type = PatchV1NotesNoteIdResponse200DataAttachedEntitiesItemEntityType(
            d.pop("entityType")
        )

        _entity_metadata = d.pop("entityMetadata", UNSET)
        entity_metadata: Union[
            Unset, PatchV1NotesNoteIdResponse200DataAttachedEntitiesItemEntityMetadata
        ]
        if isinstance(_entity_metadata, Unset):
            entity_metadata = UNSET
        else:
            entity_metadata = PatchV1NotesNoteIdResponse200DataAttachedEntitiesItemEntityMetadata.from_dict(
                _entity_metadata
            )

        patch_v1_notes_note_id_response_200_data_attached_entities_item = cls(
            entity_id=entity_id,
            entity_type=entity_type,
            entity_metadata=entity_metadata,
        )

        return patch_v1_notes_note_id_response_200_data_attached_entities_item
