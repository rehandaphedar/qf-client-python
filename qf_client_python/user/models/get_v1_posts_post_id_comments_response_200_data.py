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
    from ..models.get_v1_posts_post_id_comments_response_200_data_comments_item import (
        GetV1PostsPostIdCommentsResponse200DataCommentsItem,
    )


T = TypeVar("T", bound="GetV1PostsPostIdCommentsResponse200Data")


@_attrs_define
class GetV1PostsPostIdCommentsResponse200Data:
    """
    Attributes:
        comments (Union[Unset, list['GetV1PostsPostIdCommentsResponse200DataCommentsItem']]): List of comments that
            belong to the post.
    """

    comments: Union[
        Unset, list["GetV1PostsPostIdCommentsResponse200DataCommentsItem"]
    ] = UNSET

    def to_dict(self) -> dict[str, Any]:
        comments: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.comments, Unset):
            comments = []
            for comments_item_data in self.comments:
                comments_item = comments_item_data.to_dict()
                comments.append(comments_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if comments is not UNSET:
            field_dict["comments"] = comments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_posts_post_id_comments_response_200_data_comments_item import (
            GetV1PostsPostIdCommentsResponse200DataCommentsItem,
        )

        d = dict(src_dict)
        comments = []
        _comments = d.pop("comments", UNSET)
        for comments_item_data in _comments or []:
            comments_item = (
                GetV1PostsPostIdCommentsResponse200DataCommentsItem.from_dict(
                    comments_item_data
                )
            )

            comments.append(comments_item)

        get_v1_posts_post_id_comments_response_200_data = cls(
            comments=comments,
        )

        return get_v1_posts_post_id_comments_response_200_data
