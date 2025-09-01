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
    from ..models.get_v1_collections_collection_id_response_200_data import (
        GetV1CollectionsCollectionIdResponse200Data,
    )
    from ..models.get_v1_collections_collection_id_response_200_pagination import (
        GetV1CollectionsCollectionIdResponse200Pagination,
    )


T = TypeVar("T", bound="GetV1CollectionsCollectionIdResponse200")


@_attrs_define
class GetV1CollectionsCollectionIdResponse200:
    """
    Attributes:
        success (Union[Unset, bool]):  Example: True.
        data (Union[Unset, GetV1CollectionsCollectionIdResponse200Data]):
        pagination (Union[Unset, GetV1CollectionsCollectionIdResponse200Pagination]):
    """

    success: Union[Unset, bool] = UNSET
    data: Union[Unset, "GetV1CollectionsCollectionIdResponse200Data"] = UNSET
    pagination: Union[Unset, "GetV1CollectionsCollectionIdResponse200Pagination"] = (
        UNSET
    )

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        data: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        pagination: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if success is not UNSET:
            field_dict["success"] = success
        if data is not UNSET:
            field_dict["data"] = data
        if pagination is not UNSET:
            field_dict["pagination"] = pagination

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_collections_collection_id_response_200_data import (
            GetV1CollectionsCollectionIdResponse200Data,
        )
        from ..models.get_v1_collections_collection_id_response_200_pagination import (
            GetV1CollectionsCollectionIdResponse200Pagination,
        )

        d = dict(src_dict)
        success = d.pop("success", UNSET)

        _data = d.pop("data", UNSET)
        data: Union[Unset, GetV1CollectionsCollectionIdResponse200Data]
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = GetV1CollectionsCollectionIdResponse200Data.from_dict(_data)

        _pagination = d.pop("pagination", UNSET)
        pagination: Union[Unset, GetV1CollectionsCollectionIdResponse200Pagination]
        if isinstance(_pagination, Unset):
            pagination = UNSET
        else:
            pagination = GetV1CollectionsCollectionIdResponse200Pagination.from_dict(
                _pagination
            )

        get_v1_collections_collection_id_response_200 = cls(
            success=success,
            data=data,
            pagination=pagination,
        )

        return get_v1_collections_collection_id_response_200
