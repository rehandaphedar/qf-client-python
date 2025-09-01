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
    from ..models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_200_data import (
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200Data,
    )


T = TypeVar("T", bound="DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200")


@_attrs_define
class DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200:
    """
    Attributes:
        success (Union[Unset, bool]):  Example: True.
        data (Union[Unset, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200Data]):
    """

    success: Union[Unset, bool] = UNSET
    data: Union[
        Unset, "DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200Data"
    ] = UNSET

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        data: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if success is not UNSET:
            field_dict["success"] = success
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_200_data import (
            DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200Data,
        )

        d = dict(src_dict)
        success = d.pop("success", UNSET)

        _data = d.pop("data", UNSET)
        data: Union[
            Unset, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200Data
        ]
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200Data.from_dict(
                _data
            )

        delete_v1_collections_collection_id_bookmarks_bookmark_id_response_200 = cls(
            success=success,
            data=data,
        )

        return delete_v1_collections_collection_id_bookmarks_bookmark_id_response_200
