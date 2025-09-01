from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_200_data_message import (
    DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200DataMessage,
)
from ..types import UNSET, Unset

T = TypeVar(
    "T", bound="DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200Data"
)


@_attrs_define
class DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200Data:
    """
    Attributes:
        message (Union[Unset, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200DataMessage]):
    """

    message: Union[
        Unset, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200DataMessage
    ] = UNSET

    def to_dict(self) -> dict[str, Any]:
        message: Union[Unset, str] = UNSET
        if not isinstance(self.message, Unset):
            message = self.message.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _message = d.pop("message", UNSET)
        message: Union[
            Unset,
            DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200DataMessage,
        ]
        if isinstance(_message, Unset):
            message = UNSET
        else:
            message = DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200DataMessage(
                _message
            )

        delete_v1_collections_collection_id_bookmarks_bookmark_id_response_200_data = (
            cls(
                message=message,
            )
        )

        return (
            delete_v1_collections_collection_id_bookmarks_bookmark_id_response_200_data
        )
