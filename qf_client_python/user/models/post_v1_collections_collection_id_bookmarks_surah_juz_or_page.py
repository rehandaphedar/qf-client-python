from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.post_v1_collections_collection_id_bookmarks_surah_juz_or_page_mushaf import (
    PostV1CollectionsCollectionIdBookmarksSurahJuzOrPageMushaf,
)
from ..models.post_v1_collections_collection_id_bookmarks_surah_juz_or_page_type import (
    PostV1CollectionsCollectionIdBookmarksSurahJuzOrPageType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1CollectionsCollectionIdBookmarksSurahJuzOrPage")


@_attrs_define
class PostV1CollectionsCollectionIdBookmarksSurahJuzOrPage:
    """
    Attributes:
        key (int): Surah, Juz or page number.
        mushaf (PostV1CollectionsCollectionIdBookmarksSurahJuzOrPageMushaf): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        type_ (Union[Unset, PostV1CollectionsCollectionIdBookmarksSurahJuzOrPageType]): The bookmark type. Example:
            surah.
    """

    key: int
    mushaf: PostV1CollectionsCollectionIdBookmarksSurahJuzOrPageMushaf
    type_: Union[Unset, PostV1CollectionsCollectionIdBookmarksSurahJuzOrPageType] = (
        UNSET
    )

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        mushaf = self.mushaf.value

        type_: Union[Unset, str] = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "mushaf": mushaf,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        mushaf = PostV1CollectionsCollectionIdBookmarksSurahJuzOrPageMushaf(
            d.pop("mushaf")
        )

        _type_ = d.pop("type", UNSET)
        type_: Union[Unset, PostV1CollectionsCollectionIdBookmarksSurahJuzOrPageType]
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = PostV1CollectionsCollectionIdBookmarksSurahJuzOrPageType(_type_)

        post_v1_collections_collection_id_bookmarks_surah_juz_or_page = cls(
            key=key,
            mushaf=mushaf,
            type_=type_,
        )

        return post_v1_collections_collection_id_bookmarks_surah_juz_or_page
