from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.post_v1_bookmarks_ayah_mushaf import PostV1BookmarksAyahMushaf
from ..models.post_v1_bookmarks_ayah_type import PostV1BookmarksAyahType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1BookmarksAyah")


@_attrs_define
class PostV1BookmarksAyah:
    """
    Attributes:
        key (int): The Surah number. Example: 2.
        verse_number (int): The Ayah number to be added. Example: 3.
        mushaf (PostV1BookmarksAyahMushaf): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        type_ (Union[Unset, PostV1BookmarksAyahType]): The bookmark type. Default: PostV1BookmarksAyahType.AYAH.
    """

    key: int
    verse_number: int
    mushaf: PostV1BookmarksAyahMushaf
    type_: Union[Unset, PostV1BookmarksAyahType] = PostV1BookmarksAyahType.AYAH

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        verse_number = self.verse_number

        mushaf = self.mushaf.value

        type_: Union[Unset, str] = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "verseNumber": verse_number,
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

        verse_number = d.pop("verseNumber")

        mushaf = PostV1BookmarksAyahMushaf(d.pop("mushaf"))

        _type_ = d.pop("type", UNSET)
        type_: Union[Unset, PostV1BookmarksAyahType]
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = PostV1BookmarksAyahType(_type_)

        post_v1_bookmarks_ayah = cls(
            key=key,
            verse_number=verse_number,
            mushaf=mushaf,
            type_=type_,
        )

        return post_v1_bookmarks_ayah
