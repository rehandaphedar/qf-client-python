from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define

from ..models.get_v1_posts_filters_references_operation import (
    GetV1PostsFiltersReferencesOperation,
)
from ..models.get_v1_posts_filters_tags_operation import GetV1PostsFiltersTagsOperation
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_v1_posts_filters_references_item import (
        GetV1PostsFiltersReferencesItem,
    )


T = TypeVar("T", bound="GetV1PostsFilters")


@_attrs_define
class GetV1PostsFilters:
    """Further customize the results, you can fetch posts of specific members, post that have specific tags, post for
    specific surah, ayah range or single ayah etc.

        Attributes:
            tag_ids (Union[Unset, list[int]]): The Ids of the tags the post is attached to Example: [432].
            post_type_ids (Union[Unset, list[int]]): The Ids of the types the post is attached to Example: [1].
            tags_operation (Union[Unset, GetV1PostsFiltersTagsOperation]): **`OR`** = Will get posts that match **any** of
                the passed filters

                  **`AND`** = Will get posts that match **all** of the passed filters Example: OR.
            references (Union[Unset, list['GetV1PostsFiltersReferencesItem']]): The Surahs/Ayahs the post relates to.
                Example: [{'surahId': 2}, {'surahId': 5, 'fromAyah': 6, 'toAyah': 8}, {'surahId': 114, 'fromAyah': 2, 'toAyah':
                2}].
            references_operation (Union[Unset, GetV1PostsFiltersReferencesOperation]): **`OR`** = Will get posts that match
                **any** of the passed filters

                  **`AND`** = Will get posts that match **all** of the passed filters Example: OR.
    """

    tag_ids: Union[Unset, list[int]] = UNSET
    post_type_ids: Union[Unset, list[int]] = UNSET
    tags_operation: Union[Unset, GetV1PostsFiltersTagsOperation] = UNSET
    references: Union[Unset, list["GetV1PostsFiltersReferencesItem"]] = UNSET
    references_operation: Union[Unset, GetV1PostsFiltersReferencesOperation] = UNSET

    def to_dict(self) -> dict[str, Any]:
        tag_ids: Union[Unset, list[int]] = UNSET
        if not isinstance(self.tag_ids, Unset):
            tag_ids = self.tag_ids

        post_type_ids: Union[Unset, list[int]] = UNSET
        if not isinstance(self.post_type_ids, Unset):
            post_type_ids = self.post_type_ids

        tags_operation: Union[Unset, str] = UNSET
        if not isinstance(self.tags_operation, Unset):
            tags_operation = self.tags_operation.value

        references: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.references, Unset):
            references = []
            for references_item_data in self.references:
                references_item = references_item_data.to_dict()
                references.append(references_item)

        references_operation: Union[Unset, str] = UNSET
        if not isinstance(self.references_operation, Unset):
            references_operation = self.references_operation.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if tag_ids is not UNSET:
            field_dict["tagIds"] = tag_ids
        if post_type_ids is not UNSET:
            field_dict["postTypeIds"] = post_type_ids
        if tags_operation is not UNSET:
            field_dict["tagsOperation"] = tags_operation
        if references is not UNSET:
            field_dict["references"] = references
        if references_operation is not UNSET:
            field_dict["referencesOperation"] = references_operation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_posts_filters_references_item import (
            GetV1PostsFiltersReferencesItem,
        )

        d = dict(src_dict)
        tag_ids = cast(list[int], d.pop("tagIds", UNSET))

        post_type_ids = cast(list[int], d.pop("postTypeIds", UNSET))

        _tags_operation = d.pop("tagsOperation", UNSET)
        tags_operation: Union[Unset, GetV1PostsFiltersTagsOperation]
        if isinstance(_tags_operation, Unset):
            tags_operation = UNSET
        else:
            tags_operation = GetV1PostsFiltersTagsOperation(_tags_operation)

        references = []
        _references = d.pop("references", UNSET)
        for references_item_data in _references or []:
            references_item = GetV1PostsFiltersReferencesItem.from_dict(
                references_item_data
            )

            references.append(references_item)

        _references_operation = d.pop("referencesOperation", UNSET)
        references_operation: Union[Unset, GetV1PostsFiltersReferencesOperation]
        if isinstance(_references_operation, Unset):
            references_operation = UNSET
        else:
            references_operation = GetV1PostsFiltersReferencesOperation(
                _references_operation
            )

        get_v1_posts_filters = cls(
            tag_ids=tag_ids,
            post_type_ids=post_type_ids,
            tags_operation=tags_operation,
            references=references,
            references_operation=references_operation,
        )

        return get_v1_posts_filters
