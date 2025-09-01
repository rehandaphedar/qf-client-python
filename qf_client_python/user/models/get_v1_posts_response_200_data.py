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
    from ..models.get_v1_posts_response_200_data_posts_item import (
        GetV1PostsResponse200DataPostsItem,
    )


T = TypeVar("T", bound="GetV1PostsResponse200Data")


@_attrs_define
class GetV1PostsResponse200Data:
    """
    Attributes:
        posts (Union[Unset, list['GetV1PostsResponse200DataPostsItem']]): List of posts
        pages (Union[Unset, int]): Number of pages matching the queried posts
    """

    posts: Union[Unset, list["GetV1PostsResponse200DataPostsItem"]] = UNSET
    pages: Union[Unset, int] = UNSET

    def to_dict(self) -> dict[str, Any]:
        posts: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.posts, Unset):
            posts = []
            for posts_item_data in self.posts:
                posts_item = posts_item_data.to_dict()
                posts.append(posts_item)

        pages = self.pages

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if posts is not UNSET:
            field_dict["posts"] = posts
        if pages is not UNSET:
            field_dict["pages"] = pages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_posts_response_200_data_posts_item import (
            GetV1PostsResponse200DataPostsItem,
        )

        d = dict(src_dict)
        posts = []
        _posts = d.pop("posts", UNSET)
        for posts_item_data in _posts or []:
            posts_item = GetV1PostsResponse200DataPostsItem.from_dict(posts_item_data)

            posts.append(posts_item)

        pages = d.pop("pages", UNSET)

        get_v1_posts_response_200_data = cls(
            posts=posts,
            pages=pages,
        )

        return get_v1_posts_response_200_data
