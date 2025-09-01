from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PostsToggleLikePostIdResponse200Data")


@_attrs_define
class PostV1PostsToggleLikePostIdResponse200Data:
    """
    Attributes:
        liked (Union[Unset, bool]):
    """

    liked: Union[Unset, bool] = UNSET

    def to_dict(self) -> dict[str, Any]:
        liked = self.liked

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if liked is not UNSET:
            field_dict["liked"] = liked

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        liked = d.pop("liked", UNSET)

        post_v1_posts_toggle_like_post_id_response_200_data = cls(
            liked=liked,
        )

        return post_v1_posts_toggle_like_post_id_response_200_data
