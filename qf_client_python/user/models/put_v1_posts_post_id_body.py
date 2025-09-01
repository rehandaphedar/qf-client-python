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
    from ..models.put_v1_posts_post_id_body_references_item import (
        PutV1PostsPostIdBodyReferencesItem,
    )


T = TypeVar("T", bound="PutV1PostsPostIdBody")


@_attrs_define
class PutV1PostsPostIdBody:
    """
    Attributes:
        body (str): The body of the post. Example: I love Allah and his messenger..
        room_id (Union[Unset, int]): The Id of the room the post will be posted in. Example: 123.
        is_private (Union[Unset, bool]): Whether the post should be posted as a private note. Default: False.
        tag_ids (Union[Unset, list[int]]): The Ids of the tags the post is attached to Example: [432].
        references (Union[Unset, list['PutV1PostsPostIdBodyReferencesItem']]): The Surahs/Ayahs the post relates to. If
            `references` is not passed with update post API, existing references of the post will be removed. Example:
            [{'surahId': 2}, {'surahId': 5, 'fromAyah': 6, 'toAyah': 8}, {'surahId': 114, 'fromAyah': 2, 'toAyah': 2}].
    """

    body: str
    room_id: Union[Unset, int] = UNSET
    is_private: Union[Unset, bool] = False
    tag_ids: Union[Unset, list[int]] = UNSET
    references: Union[Unset, list["PutV1PostsPostIdBodyReferencesItem"]] = UNSET

    def to_dict(self) -> dict[str, Any]:
        body = self.body

        room_id = self.room_id

        is_private = self.is_private

        tag_ids: Union[Unset, list[int]] = UNSET
        if not isinstance(self.tag_ids, Unset):
            tag_ids = self.tag_ids

        references: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.references, Unset):
            references = []
            for references_item_data in self.references:
                references_item = references_item_data.to_dict()
                references.append(references_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "body": body,
            }
        )
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if is_private is not UNSET:
            field_dict["isPrivate"] = is_private
        if tag_ids is not UNSET:
            field_dict["tagIds"] = tag_ids
        if references is not UNSET:
            field_dict["references"] = references

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.put_v1_posts_post_id_body_references_item import (
            PutV1PostsPostIdBodyReferencesItem,
        )

        d = dict(src_dict)
        body = d.pop("body")

        room_id = d.pop("roomId", UNSET)

        is_private = d.pop("isPrivate", UNSET)

        tag_ids = cast(list[int], d.pop("tagIds", UNSET))

        references = []
        _references = d.pop("references", UNSET)
        for references_item_data in _references or []:
            references_item = PutV1PostsPostIdBodyReferencesItem.from_dict(
                references_item_data
            )

            references.append(references_item)

        put_v1_posts_post_id_body = cls(
            body=body,
            room_id=room_id,
            is_private=is_private,
            tag_ids=tag_ids,
            references=references,
        )

        return put_v1_posts_post_id_body
