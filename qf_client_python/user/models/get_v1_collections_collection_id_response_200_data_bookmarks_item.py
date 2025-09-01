import datetime
from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1CollectionsCollectionIdResponse200DataBookmarksItem")


@_attrs_define
class GetV1CollectionsCollectionIdResponse200DataBookmarksItem:
    """
    Attributes:
        id (str):  Example: cmeswve9a0005d294cyz4auth.
        created_at (datetime.datetime):  Example: 2023-01-21T07:28:13.023Z.
        type_ (str):  Example: ayah.
        key (int):  Example: 1.
        verse_number (Union[Unset, int]):  Example: 5.
        group (Union[Unset, str]):
    """

    id: str
    created_at: datetime.datetime
    type_: str
    key: int
    verse_number: Union[Unset, int] = UNSET
    group: Union[Unset, str] = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        created_at = self.created_at.isoformat()

        type_ = self.type_

        key = self.key

        verse_number = self.verse_number

        group = self.group

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "createdAt": created_at,
                "type": type_,
                "key": key,
            }
        )
        if verse_number is not UNSET:
            field_dict["verseNumber"] = verse_number
        if group is not UNSET:
            field_dict["group"] = group

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        created_at = isoparse(d.pop("createdAt"))

        type_ = d.pop("type")

        key = d.pop("key")

        verse_number = d.pop("verseNumber", UNSET)

        group = d.pop("group", UNSET)

        get_v1_collections_collection_id_response_200_data_bookmarks_item = cls(
            id=id,
            created_at=created_at,
            type_=type_,
            key=key,
            verse_number=verse_number,
            group=group,
        )

        return get_v1_collections_collection_id_response_200_data_bookmarks_item
