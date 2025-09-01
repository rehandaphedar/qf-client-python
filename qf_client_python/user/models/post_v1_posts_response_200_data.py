from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.post_v1_posts_response_200_data_message import (
    PostV1PostsResponse200DataMessage,
)
from ..models.post_v1_posts_response_200_data_post_id import (
    PostV1PostsResponse200DataPostId,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PostsResponse200Data")


@_attrs_define
class PostV1PostsResponse200Data:
    """
    Attributes:
        message (Union[Unset, PostV1PostsResponse200DataMessage]):
        post_id (Union[Unset, PostV1PostsResponse200DataPostId]):
    """

    message: Union[Unset, PostV1PostsResponse200DataMessage] = UNSET
    post_id: Union[Unset, PostV1PostsResponse200DataPostId] = UNSET

    def to_dict(self) -> dict[str, Any]:
        message: Union[Unset, str] = UNSET
        if not isinstance(self.message, Unset):
            message = self.message.value

        post_id: Union[Unset, int] = UNSET
        if not isinstance(self.post_id, Unset):
            post_id = self.post_id.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if message is not UNSET:
            field_dict["message"] = message
        if post_id is not UNSET:
            field_dict["postId"] = post_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _message = d.pop("message", UNSET)
        message: Union[Unset, PostV1PostsResponse200DataMessage]
        if isinstance(_message, Unset):
            message = UNSET
        else:
            message = PostV1PostsResponse200DataMessage(_message)

        _post_id = d.pop("postId", UNSET)
        post_id: Union[Unset, PostV1PostsResponse200DataPostId]
        if isinstance(_post_id, Unset):
            post_id = UNSET
        else:
            post_id = PostV1PostsResponse200DataPostId(_post_id)

        post_v1_posts_response_200_data = cls(
            message=message,
            post_id=post_id,
        )

        return post_v1_posts_response_200_data
