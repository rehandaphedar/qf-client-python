import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_v1_notes_by_attached_entity_response_200_data_item_attached_entities_item import (
        GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItem,
    )


T = TypeVar("T", bound="GetV1NotesByAttachedEntityResponse200DataItem")


@_attrs_define
class GetV1NotesByAttachedEntityResponse200DataItem:
    """
    Attributes:
        id (str): The unique identifier of the note. Example: asdasdqwe1231.
        created_at (datetime.datetime): The creation date of the note. Example: 2023-01-21T07:28:13.023Z.
        updated_at (datetime.datetime): The last update date of the note. Example: 2023-01-22T07:28:13.023Z.
        body (str): The main content of the note, must be between the specified minimum and maximum length. Example:
            This is a sample note body..
        source (Union[Unset, str]): The source of the note. Example: we23412312weq.
        attached_entities (Union[Unset, list['GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItem']]): An
            array of attached entities associated with the note.
        ranges (Union[Unset, list[str]]): An array of verse ranges associated with the note. Example: ['2:255-2:257'].
    """

    id: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    body: str
    source: Union[Unset, str] = UNSET
    attached_entities: Union[
        Unset, list["GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItem"]
    ] = UNSET
    ranges: Union[Unset, list[str]] = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        body = self.body

        source = self.source

        attached_entities: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.attached_entities, Unset):
            attached_entities = []
            for attached_entities_item_data in self.attached_entities:
                attached_entities_item = attached_entities_item_data.to_dict()
                attached_entities.append(attached_entities_item)

        ranges: Union[Unset, list[str]] = UNSET
        if not isinstance(self.ranges, Unset):
            ranges = self.ranges

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "body": body,
            }
        )
        if source is not UNSET:
            field_dict["source"] = source
        if attached_entities is not UNSET:
            field_dict["attachedEntities"] = attached_entities
        if ranges is not UNSET:
            field_dict["ranges"] = ranges

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_notes_by_attached_entity_response_200_data_item_attached_entities_item import (
            GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItem,
        )

        d = dict(src_dict)
        id = d.pop("id")

        created_at = isoparse(d.pop("createdAt"))

        updated_at = isoparse(d.pop("updatedAt"))

        body = d.pop("body")

        source = d.pop("source", UNSET)

        attached_entities = []
        _attached_entities = d.pop("attachedEntities", UNSET)
        for attached_entities_item_data in _attached_entities or []:
            attached_entities_item = GetV1NotesByAttachedEntityResponse200DataItemAttachedEntitiesItem.from_dict(
                attached_entities_item_data
            )

            attached_entities.append(attached_entities_item)

        ranges = cast(list[str], d.pop("ranges", UNSET))

        get_v1_notes_by_attached_entity_response_200_data_item = cls(
            id=id,
            created_at=created_at,
            updated_at=updated_at,
            body=body,
            source=source,
            attached_entities=attached_entities,
            ranges=ranges,
        )

        return get_v1_notes_by_attached_entity_response_200_data_item
