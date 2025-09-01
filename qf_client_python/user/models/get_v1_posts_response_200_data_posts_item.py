from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define

from ..models.get_v1_posts_response_200_data_posts_item_room_post_status import (
    GetV1PostsResponse200DataPostsItemRoomPostStatus,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_v1_posts_response_200_data_posts_item_author import (
        GetV1PostsResponse200DataPostsItemAuthor,
    )
    from ..models.get_v1_posts_response_200_data_posts_item_comments_item import (
        GetV1PostsResponse200DataPostsItemCommentsItem,
    )
    from ..models.get_v1_posts_response_200_data_posts_item_references_item import (
        GetV1PostsResponse200DataPostsItemReferencesItem,
    )
    from ..models.get_v1_posts_response_200_data_posts_item_tags_item import (
        GetV1PostsResponse200DataPostsItemTagsItem,
    )


T = TypeVar("T", bound="GetV1PostsResponse200DataPostsItem")


@_attrs_define
class GetV1PostsResponse200DataPostsItem:
    """
    Attributes:
        id (int): The ID of the post. Example: 123.
        body (str): The body of the post. Example: This is a reflection example!.
        likes (int): The number of likes. Example: 5.
        is_private (bool): Whether the post should be publicly viewed or not. Default: False.
        published_at (str): The date the post was published at. Format of the date is `MMMM dd, yyyy HH:mm` Example:
            March 03, 2023 05:45.
        created_at (str): The date the post was created at. Format of the date is `MMMM dd, yyyy HH:mm` Example: March
            03, 2023 05:45.
        last_updated (str): The date the post was last updated. Format of the date is `MMMM dd, yyyy HH:mm` Example:
            March 03, 2023 05:45.
        language (str): The language of the post. Example: ENGLISH.
        liked (bool): Whether the post was liked by the current user or not. Default: False.
        saved (bool): Whether the post was saved by the current user or not. Default: False.
        verified (bool): Whether the post is verified or not. Default: False.
        hidden (bool): Whether the post is hidden or not. Default: False.
        views (int): The number of views. Example: 5.
        global_ (bool): Whether the post is global or not. A post inside a room can be set to global and becomes visible
            to everyone. Default: False.
        editable (bool): Whether the post is editable or not. It will be `true` if the post belongs to the current user.
            Default: False.
        deletable (bool): Whether the post is deletable or not. It will be `true` if the post belongs to the current
            user. Default: False.
        reportable (bool): Whether the current user can report the post or not. Default: False.
        restorable (bool): Whether the current user can restore the post after it was deleted or not. Default: False.
        comments_count (int): The number of comments the post has. This includes private comments. Example: 5.
        public_comments_count (int): The number of public comments the post has. Example: 5.
        room_id (Union[None, int]): The Id of the room the post belongs to. Example: 123.
        group (Union[None, str]): The name of the group the post belongs to. Will be `null` it the post does not belong
            to a group. Example: Muslim American Society.
        group_link (Union[None, str]): The link to the group the post belongs to. Will be `null` it the post does not
            belong to a group. Example: Muslim American Society.
        post_title (str): A social-media sharable title of the post. Example: Osama Sayed's Reflection on Surah Al-
            Aadiyaat:8.
        room_post_status (GetV1PostsResponse200DataPostsItemRoomPostStatus): The room post status. Example: as_room.
        estimated_reading_time (float): The average number of milliseconds it takes to read the post. It can be `0` if
            the value could not be estimated. Example: 55018.9.
        author (Union[Unset, GetV1PostsResponse200DataPostsItemAuthor]): Details about the author.
        comments (Union[Unset, list['GetV1PostsResponse200DataPostsItemCommentsItem']]): List of comments that belong to
            the post.
        references (Union[Unset, list['GetV1PostsResponse200DataPostsItemReferencesItem']]):  Example: [{'surahId': 2},
            {'surahId': 5, 'fromAyah': 6, 'toAyah': 8}, {'surahId': 114, 'fromAyah': 2, 'toAyah': 2}].
        tags (Union[Unset, list['GetV1PostsResponse200DataPostsItemTagsItem']]): List of tags the post belongs to. If
            `tags` not passed with update post API, existing references of the post will be removed. Example: [{'id': 1698,
            'name': 'PodTafseer', 'language': 'ENGLISH'}].
    """

    id: int
    body: str
    likes: int
    published_at: str
    created_at: str
    last_updated: str
    language: str
    views: int
    comments_count: int
    public_comments_count: int
    room_id: Union[None, int]
    group: Union[None, str]
    group_link: Union[None, str]
    post_title: str
    room_post_status: GetV1PostsResponse200DataPostsItemRoomPostStatus
    estimated_reading_time: float
    is_private: bool = False
    liked: bool = False
    saved: bool = False
    verified: bool = False
    hidden: bool = False
    global_: bool = False
    editable: bool = False
    deletable: bool = False
    reportable: bool = False
    restorable: bool = False
    author: Union[Unset, "GetV1PostsResponse200DataPostsItemAuthor"] = UNSET
    comments: Union[Unset, list["GetV1PostsResponse200DataPostsItemCommentsItem"]] = (
        UNSET
    )
    references: Union[
        Unset, list["GetV1PostsResponse200DataPostsItemReferencesItem"]
    ] = UNSET
    tags: Union[Unset, list["GetV1PostsResponse200DataPostsItemTagsItem"]] = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        body = self.body

        likes = self.likes

        is_private = self.is_private

        published_at = self.published_at

        created_at = self.created_at

        last_updated = self.last_updated

        language = self.language

        liked = self.liked

        saved = self.saved

        verified = self.verified

        hidden = self.hidden

        views = self.views

        global_ = self.global_

        editable = self.editable

        deletable = self.deletable

        reportable = self.reportable

        restorable = self.restorable

        comments_count = self.comments_count

        public_comments_count = self.public_comments_count

        room_id: Union[None, int]
        room_id = self.room_id

        group: Union[None, str]
        group = self.group

        group_link: Union[None, str]
        group_link = self.group_link

        post_title = self.post_title

        room_post_status = self.room_post_status.value

        estimated_reading_time = self.estimated_reading_time

        author: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.author, Unset):
            author = self.author.to_dict()

        comments: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.comments, Unset):
            comments = []
            for comments_item_data in self.comments:
                comments_item = comments_item_data.to_dict()
                comments.append(comments_item)

        references: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.references, Unset):
            references = []
            for references_item_data in self.references:
                references_item = references_item_data.to_dict()
                references.append(references_item)

        tags: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.tags, Unset):
            tags = []
            for tags_item_data in self.tags:
                tags_item = tags_item_data.to_dict()
                tags.append(tags_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "body": body,
                "likes": likes,
                "isPrivate": is_private,
                "publishedAt": published_at,
                "createdAt": created_at,
                "lastUpdated": last_updated,
                "language": language,
                "liked": liked,
                "saved": saved,
                "verified": verified,
                "hidden": hidden,
                "views": views,
                "global": global_,
                "editable": editable,
                "deletable": deletable,
                "reportable": reportable,
                "restorable": restorable,
                "commentsCount": comments_count,
                "publicCommentsCount": public_comments_count,
                "roomId": room_id,
                "group": group,
                "groupLink": group_link,
                "postTitle": post_title,
                "roomPostStatus": room_post_status,
                "estimatedReadingTime": estimated_reading_time,
            }
        )
        if author is not UNSET:
            field_dict["author"] = author
        if comments is not UNSET:
            field_dict["comments"] = comments
        if references is not UNSET:
            field_dict["references"] = references
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_posts_response_200_data_posts_item_author import (
            GetV1PostsResponse200DataPostsItemAuthor,
        )
        from ..models.get_v1_posts_response_200_data_posts_item_comments_item import (
            GetV1PostsResponse200DataPostsItemCommentsItem,
        )
        from ..models.get_v1_posts_response_200_data_posts_item_references_item import (
            GetV1PostsResponse200DataPostsItemReferencesItem,
        )
        from ..models.get_v1_posts_response_200_data_posts_item_tags_item import (
            GetV1PostsResponse200DataPostsItemTagsItem,
        )

        d = dict(src_dict)
        id = d.pop("id")

        body = d.pop("body")

        likes = d.pop("likes")

        is_private = d.pop("isPrivate")

        published_at = d.pop("publishedAt")

        created_at = d.pop("createdAt")

        last_updated = d.pop("lastUpdated")

        language = d.pop("language")

        liked = d.pop("liked")

        saved = d.pop("saved")

        verified = d.pop("verified")

        hidden = d.pop("hidden")

        views = d.pop("views")

        global_ = d.pop("global")

        editable = d.pop("editable")

        deletable = d.pop("deletable")

        reportable = d.pop("reportable")

        restorable = d.pop("restorable")

        comments_count = d.pop("commentsCount")

        public_comments_count = d.pop("publicCommentsCount")

        def _parse_room_id(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        room_id = _parse_room_id(d.pop("roomId"))

        def _parse_group(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        group = _parse_group(d.pop("group"))

        def _parse_group_link(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        group_link = _parse_group_link(d.pop("groupLink"))

        post_title = d.pop("postTitle")

        room_post_status = GetV1PostsResponse200DataPostsItemRoomPostStatus(
            d.pop("roomPostStatus")
        )

        estimated_reading_time = d.pop("estimatedReadingTime")

        _author = d.pop("author", UNSET)
        author: Union[Unset, GetV1PostsResponse200DataPostsItemAuthor]
        if isinstance(_author, Unset):
            author = UNSET
        else:
            author = GetV1PostsResponse200DataPostsItemAuthor.from_dict(_author)

        comments = []
        _comments = d.pop("comments", UNSET)
        for comments_item_data in _comments or []:
            comments_item = GetV1PostsResponse200DataPostsItemCommentsItem.from_dict(
                comments_item_data
            )

            comments.append(comments_item)

        references = []
        _references = d.pop("references", UNSET)
        for references_item_data in _references or []:
            references_item = (
                GetV1PostsResponse200DataPostsItemReferencesItem.from_dict(
                    references_item_data
                )
            )

            references.append(references_item)

        tags = []
        _tags = d.pop("tags", UNSET)
        for tags_item_data in _tags or []:
            tags_item = GetV1PostsResponse200DataPostsItemTagsItem.from_dict(
                tags_item_data
            )

            tags.append(tags_item)

        get_v1_posts_response_200_data_posts_item = cls(
            id=id,
            body=body,
            likes=likes,
            is_private=is_private,
            published_at=published_at,
            created_at=created_at,
            last_updated=last_updated,
            language=language,
            liked=liked,
            saved=saved,
            verified=verified,
            hidden=hidden,
            views=views,
            global_=global_,
            editable=editable,
            deletable=deletable,
            reportable=reportable,
            restorable=restorable,
            comments_count=comments_count,
            public_comments_count=public_comments_count,
            room_id=room_id,
            group=group,
            group_link=group_link,
            post_title=post_title,
            room_post_status=room_post_status,
            estimated_reading_time=estimated_reading_time,
            author=author,
            comments=comments,
            references=references,
            tags=tags,
        )

        return get_v1_posts_response_200_data_posts_item
