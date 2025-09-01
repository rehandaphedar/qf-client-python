from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1CommentsBodyType0")


@_attrs_define
class PostV1CommentsBodyType0:
    """
    Attributes:
        body (str): The body of the comment. Example: Amazing post mashAllah!.
        post_id (int): The ID of the post the comment will be added to. Example: 123.
        is_private (Union[Unset, bool]): Whether the comment should be publicly viewed or not. Default: False.
    """

    body: str
    post_id: int
    is_private: Union[Unset, bool] = False

    def to_dict(self) -> dict[str, Any]:
        body = self.body

        post_id = self.post_id

        is_private = self.is_private

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "body": body,
                "postId": post_id,
            }
        )
        if is_private is not UNSET:
            field_dict["isPrivate"] = is_private

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        body = d.pop("body")

        post_id = d.pop("postId")

        is_private = d.pop("isPrivate", UNSET)

        post_v1_comments_body_type_0 = cls(
            body=body,
            post_id=post_id,
            is_private=is_private,
        )

        return post_v1_comments_body_type_0
