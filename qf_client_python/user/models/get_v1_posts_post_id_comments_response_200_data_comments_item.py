from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_v1_posts_post_id_comments_response_200_data_comments_item_author import (
        GetV1PostsPostIdCommentsResponse200DataCommentsItemAuthor,
    )


T = TypeVar("T", bound="GetV1PostsPostIdCommentsResponse200DataCommentsItem")


@_attrs_define
class GetV1PostsPostIdCommentsResponse200DataCommentsItem:
    """
    Attributes:
        id (int): The id of the comment. Example: 135.
        created_at (str): The creation date of the comment. Example: 2018-06-27T14:49:10.000Z.
        hidden (bool): Whether the comment is hidden.
        body (str): The body of the comment. Example: Ma shaa Allah Lahawla walaquwata illa billah.
        parent_id (Union[None, int]): The parent comment's id. Will be `null` if this comment does not have a parent.
            Example: 135.
        author (Union[Unset, GetV1PostsPostIdCommentsResponse200DataCommentsItemAuthor]): Details about the author.
    """

    id: int
    created_at: str
    hidden: bool
    body: str
    parent_id: Union[None, int]
    author: Union[
        Unset, "GetV1PostsPostIdCommentsResponse200DataCommentsItemAuthor"
    ] = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        created_at = self.created_at

        hidden = self.hidden

        body = self.body

        parent_id: Union[None, int]
        parent_id = self.parent_id

        author: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.author, Unset):
            author = self.author.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "createdAt": created_at,
                "hidden": hidden,
                "body": body,
                "parentId": parent_id,
            }
        )
        if author is not UNSET:
            field_dict["author"] = author

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_posts_post_id_comments_response_200_data_comments_item_author import (
            GetV1PostsPostIdCommentsResponse200DataCommentsItemAuthor,
        )

        d = dict(src_dict)
        id = d.pop("id")

        created_at = d.pop("createdAt")

        hidden = d.pop("hidden")

        body = d.pop("body")

        def _parse_parent_id(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        parent_id = _parse_parent_id(d.pop("parentId"))

        _author = d.pop("author", UNSET)
        author: Union[Unset, GetV1PostsPostIdCommentsResponse200DataCommentsItemAuthor]
        if isinstance(_author, Unset):
            author = UNSET
        else:
            author = (
                GetV1PostsPostIdCommentsResponse200DataCommentsItemAuthor.from_dict(
                    _author
                )
            )

        get_v1_posts_post_id_comments_response_200_data_comments_item = cls(
            id=id,
            created_at=created_at,
            hidden=hidden,
            body=body,
            parent_id=parent_id,
            author=author,
        )

        return get_v1_posts_post_id_comments_response_200_data_comments_item
