from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_v1_collections_collection_id_response_200_data_bookmarks_item import (
        GetV1CollectionsCollectionIdResponse200DataBookmarksItem,
    )
    from ..models.get_v1_collections_collection_id_response_200_data_collection import (
        GetV1CollectionsCollectionIdResponse200DataCollection,
    )


T = TypeVar("T", bound="GetV1CollectionsCollectionIdResponse200Data")


@_attrs_define
class GetV1CollectionsCollectionIdResponse200Data:
    """
    Attributes:
        collection (Union[Unset, GetV1CollectionsCollectionIdResponse200DataCollection]):
        bookmarks (Union[Unset, list['GetV1CollectionsCollectionIdResponse200DataBookmarksItem']]):
    """

    collection: Union[
        Unset, "GetV1CollectionsCollectionIdResponse200DataCollection"
    ] = UNSET
    bookmarks: Union[
        Unset, list["GetV1CollectionsCollectionIdResponse200DataBookmarksItem"]
    ] = UNSET

    def to_dict(self) -> dict[str, Any]:
        collection: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.collection, Unset):
            collection = self.collection.to_dict()

        bookmarks: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.bookmarks, Unset):
            bookmarks = []
            for bookmarks_item_data in self.bookmarks:
                bookmarks_item = bookmarks_item_data.to_dict()
                bookmarks.append(bookmarks_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if collection is not UNSET:
            field_dict["collection"] = collection
        if bookmarks is not UNSET:
            field_dict["bookmarks"] = bookmarks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_collections_collection_id_response_200_data_bookmarks_item import (
            GetV1CollectionsCollectionIdResponse200DataBookmarksItem,
        )
        from ..models.get_v1_collections_collection_id_response_200_data_collection import (
            GetV1CollectionsCollectionIdResponse200DataCollection,
        )

        d = dict(src_dict)
        _collection = d.pop("collection", UNSET)
        collection: Union[Unset, GetV1CollectionsCollectionIdResponse200DataCollection]
        if isinstance(_collection, Unset):
            collection = UNSET
        else:
            collection = (
                GetV1CollectionsCollectionIdResponse200DataCollection.from_dict(
                    _collection
                )
            )

        bookmarks = []
        _bookmarks = d.pop("bookmarks", UNSET)
        for bookmarks_item_data in _bookmarks or []:
            bookmarks_item = (
                GetV1CollectionsCollectionIdResponse200DataBookmarksItem.from_dict(
                    bookmarks_item_data
                )
            )

            bookmarks.append(bookmarks_item)

        get_v1_collections_collection_id_response_200_data = cls(
            collection=collection,
            bookmarks=bookmarks,
        )

        return get_v1_collections_collection_id_response_200_data
