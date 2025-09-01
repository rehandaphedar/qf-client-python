from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PostsViewPostIdResponse200Data")


@_attrs_define
class PostV1PostsViewPostIdResponse200Data:
    """
    Attributes:
        success (Union[Unset, bool]):
    """

    success: Union[Unset, bool] = UNSET

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if success is not UNSET:
            field_dict["success"] = success

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        success = d.pop("success", UNSET)

        post_v1_posts_view_post_id_response_200_data = cls(
            success=success,
        )

        return post_v1_posts_view_post_id_response_200_data
