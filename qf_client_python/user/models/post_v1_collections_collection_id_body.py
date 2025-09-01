from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PostV1CollectionsCollectionIdBody")


@_attrs_define
class PostV1CollectionsCollectionIdBody:
    """
    Attributes:
        name (str): The new name of the collection to be updated.
    """

    name: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        post_v1_collections_collection_id_body = cls(
            name=name,
        )

        return post_v1_collections_collection_id_body
