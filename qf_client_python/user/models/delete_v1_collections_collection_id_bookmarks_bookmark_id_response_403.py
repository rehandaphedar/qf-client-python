from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403")


@_attrs_define
class DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403:
    """
    Attributes:
        message (Union[Unset, str]):  Example: The server understood the request, but refuses to authorize it.
        type_ (Union[Unset, str]):  Example: forbidden.
        success (Union[Unset, bool]):
    """

    message: Union[Unset, str] = UNSET
    type_: Union[Unset, str] = UNSET
    success: Union[Unset, bool] = UNSET

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        type_ = self.type_

        success = self.success

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if message is not UNSET:
            field_dict["message"] = message
        if type_ is not UNSET:
            field_dict["type"] = type_
        if success is not UNSET:
            field_dict["success"] = success

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message", UNSET)

        type_ = d.pop("type", UNSET)

        success = d.pop("success", UNSET)

        delete_v1_collections_collection_id_bookmarks_bookmark_id_response_403 = cls(
            message=message,
            type_=type_,
            success=success,
        )

        return delete_v1_collections_collection_id_bookmarks_bookmark_id_response_403
