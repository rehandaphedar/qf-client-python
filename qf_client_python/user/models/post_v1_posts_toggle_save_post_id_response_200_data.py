from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PostsToggleSavePostIdResponse200Data")


@_attrs_define
class PostV1PostsToggleSavePostIdResponse200Data:
    """
    Attributes:
        saved (Union[Unset, bool]):
    """

    saved: Union[Unset, bool] = UNSET

    def to_dict(self) -> dict[str, Any]:
        saved = self.saved

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if saved is not UNSET:
            field_dict["saved"] = saved

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        saved = d.pop("saved", UNSET)

        post_v1_posts_toggle_save_post_id_response_200_data = cls(
            saved=saved,
        )

        return post_v1_posts_toggle_save_post_id_response_200_data
