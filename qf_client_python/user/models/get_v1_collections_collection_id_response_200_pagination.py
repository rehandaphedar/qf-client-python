from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1CollectionsCollectionIdResponse200Pagination")


@_attrs_define
class GetV1CollectionsCollectionIdResponse200Pagination:
    """
    Attributes:
        start_cursor (Union[Unset, str]):  Example: cmeswvdwj0002d294b1t5djyb.
        end_cursor (Union[Unset, str]):  Example: cmeswvdwj0003d29414082uyd.
        has_next_page (Union[Unset, bool]):  Example: True.
        has_previous_page (Union[Unset, bool]):
    """

    start_cursor: Union[Unset, str] = UNSET
    end_cursor: Union[Unset, str] = UNSET
    has_next_page: Union[Unset, bool] = UNSET
    has_previous_page: Union[Unset, bool] = UNSET

    def to_dict(self) -> dict[str, Any]:
        start_cursor = self.start_cursor

        end_cursor = self.end_cursor

        has_next_page = self.has_next_page

        has_previous_page = self.has_previous_page

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if start_cursor is not UNSET:
            field_dict["startCursor"] = start_cursor
        if end_cursor is not UNSET:
            field_dict["endCursor"] = end_cursor
        if has_next_page is not UNSET:
            field_dict["hasNextPage"] = has_next_page
        if has_previous_page is not UNSET:
            field_dict["hasPreviousPage"] = has_previous_page

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        start_cursor = d.pop("startCursor", UNSET)

        end_cursor = d.pop("endCursor", UNSET)

        has_next_page = d.pop("hasNextPage", UNSET)

        has_previous_page = d.pop("hasPreviousPage", UNSET)

        get_v1_collections_collection_id_response_200_pagination = cls(
            start_cursor=start_cursor,
            end_cursor=end_cursor,
            has_next_page=has_next_page,
            has_previous_page=has_previous_page,
        )

        return get_v1_collections_collection_id_response_200_pagination
