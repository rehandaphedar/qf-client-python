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
    from ..models.comment_author import CommentAuthor


T = TypeVar("T", bound="Comment")


@_attrs_define
class Comment:
    """
    Attributes:
        id (int): The id of the comment. Example: 135.
        created_at (str): The creation date of the comment. Example: 2018-06-27T14:49:10.000Z.
        hidden (bool): Whether the comment is hidden.
        body (str): The body of the comment. Example: Ma shaa Allah Lahawla walaquwata illa billah.
        parent_id (Union[None, int]): The parent comment's id. Will be `null` if this comment does not have a parent.
            Example: 135.
        author (Union[Unset, CommentAuthor]): Details about the author.
    """

    id: int
    created_at: str
    hidden: bool
    body: str
    parent_id: Union[None, int]
    author: Union[Unset, "CommentAuthor"] = UNSET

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
        from ..models.comment_author import CommentAuthor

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
        author: Union[Unset, CommentAuthor]
        if isinstance(_author, Unset):
            author = UNSET
        else:
            author = CommentAuthor.from_dict(_author)

        comment = cls(
            id=id,
            created_at=created_at,
            hidden=hidden,
            body=body,
            parent_id=parent_id,
            author=author,
        )

        return comment
