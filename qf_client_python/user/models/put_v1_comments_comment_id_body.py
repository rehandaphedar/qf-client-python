from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PutV1CommentsCommentIdBody")


@_attrs_define
class PutV1CommentsCommentIdBody:
    """
    Attributes:
        body (str): The updated body of the comment. Example: Amazing post mashAllah!!.
    """

    body: str

    def to_dict(self) -> dict[str, Any]:
        body = self.body

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "body": body,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        body = d.pop("body")

        put_v1_comments_comment_id_body = cls(
            body=body,
        )

        return put_v1_comments_comment_id_body
