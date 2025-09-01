from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.get_v1_notes_by_attached_entity_response_200_data_item_attached_entities_item_entity_type import (
    GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItemEntityType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_v1_notes_by_attached_entity_response_200_data_item_attached_entities_item_entity_metadata import (
        GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItemEntityMetadata,
    )


T = TypeVar(
    "T", bound="GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItem"
)


@_attrs_define
class GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItem:
    """
    Attributes:
        entity_id (str): The unique identifier for the attached entity. Example: entity123.
        entity_type (GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItemEntityType): The type of the
            attached entity, must be one of the predefined NoteEntityType values. Example: reflection.
        entity_metadata (Union[Unset, GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItemEntityMetadata]):
            Additional metadata for the attached entity. Example: {'key': 'value'}.
    """

    entity_id: str
    entity_type: (
        GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItemEntityType
    )
    entity_metadata: Union[
        Unset,
        "GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItemEntityMetadata",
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
        from ..models.get_v1_notes_by_attached_entity_response_200_data_item_attached_entities_item_entity_metadata import (
            GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItemEntityMetadata,
        )

        d = dict(src_dict)
        entity_id = d.pop("entityId")

        entity_type = (
            GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItemEntityType(
                d.pop("entityType")
            )
        )

        _entity_metadata = d.pop("entityMetadata", UNSET)
        entity_metadata: Union[
            Unset,
            GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItemEntityMetadata,
        ]
        if isinstance(_entity_metadata, Unset):
            entity_metadata = UNSET
        else:
            entity_metadata = GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItemEntityMetadata.from_dict(
                _entity_metadata
            )

        get_v1_notes_by_attached_entity_response_200_data_item_attached_entities_item = cls(
            entity_id=entity_id,
            entity_type=entity_type,
            entity_metadata=entity_metadata,
        )

        return get_v1_notes_by_attached_entity_response_200_data_item_attached_entities_item
