import datetime
from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
)

from attrs import define as _attrs_define
from dateutil.parser import isoparse

T = TypeVar("T", bound="PostV1CollectionsResponse200Data")


@_attrs_define
class PostV1CollectionsResponse200Data:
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

        post_v1_collections_response_200_data = cls(
            id=id,
            updated_at=updated_at,
            name=name,
        )

        return post_v1_collections_response_200_data
