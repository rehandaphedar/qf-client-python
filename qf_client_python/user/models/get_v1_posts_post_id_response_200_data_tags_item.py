from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetV1PostsPostIdResponse200DataTagsItem")


@_attrs_define
class GetV1PostsPostIdResponse200DataTagsItem:
    """
    Attributes:
        id (int): The Id of the tag Example: 1.
        name (str): The name of the tag. Example: PodTafseer.
        language (str): The language of the tag. Example: ENGLISH.
    """

    id: int
    name: str
    language: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        language = self.language

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "language": language,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        language = d.pop("language")

        get_v1_posts_post_id_response_200_data_tags_item = cls(
            id=id,
            name=name,
            language=language,
        )

        return get_v1_posts_post_id_response_200_data_tags_item
