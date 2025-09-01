import datetime
from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
)

from attrs import define as _attrs_define
from dateutil.parser import isoparse

T = TypeVar("T", bound="GetV1CollectionsCollectionIdResponse200DataCollection")


@_attrs_define
class GetV1CollectionsCollectionIdResponse200DataCollection:
    """
    Attributes:
        id (str):  Example: cmeswvedh0007d294csure4n1.
        updated_at (datetime.datetime):  Example: 2023-01-21T07:28:13.023Z.
        name (str):  Example: Woman in Quran.
    """

    id: str
    updated_at: datetime.datetime
    name: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        updated_at = self.updated_at.isoformat()

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "updatedAt": updated_at,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        updated_at = isoparse(d.pop("updatedAt"))

        name = d.pop("name")

        get_v1_collections_collection_id_response_200_data_collection = cls(
            id=id,
            updated_at=updated_at,
            name=name,
        )

        return get_v1_collections_collection_id_response_200_data_collection
