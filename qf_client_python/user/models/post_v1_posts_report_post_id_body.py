from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.post_v1_posts_report_post_id_body_abuse import (
    PostV1PostsReportPostIdBodyAbuse,
)

T = TypeVar("T", bound="PostV1PostsReportPostIdBody")


@_attrs_define
class PostV1PostsReportPostIdBody:
    """
    Attributes:
        abuse (PostV1PostsReportPostIdBodyAbuse): The report abuse type Example: Inappropriate content.
        comment (str): Report description/details. Example: Very inappropriate!.
    """

    abuse: PostV1PostsReportPostIdBodyAbuse
    comment: str

    def to_dict(self) -> dict[str, Any]:
        abuse = self.abuse.value

        comment = self.comment

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "abuse": abuse,
                "comment": comment,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        abuse = PostV1PostsReportPostIdBodyAbuse(d.pop("abuse"))

        comment = d.pop("comment")

        post_v1_posts_report_post_id_body = cls(
            abuse=abuse,
            comment=comment,
        )

        return post_v1_posts_report_post_id_body
