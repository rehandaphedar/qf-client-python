from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1PostsResponse200DataPostsItemReferencesItem")


@_attrs_define
class GetV1PostsResponse200DataPostsItemReferencesItem:
    """
    Attributes:
        surah_id (int): The Surah number Example: 1.
        from_ayah (Union[None, Unset, int]): The start of the range of Ayah(s) in a Surah that the post relates to.

             If it's a single Ayah,`fromAyah` and `toAyah` should have the same value.

             If the post belongs to the entire Surah, `fromAyah` and `toAyah` should be left empty Example: 5.
        to_ayah (Union[None, Unset, int]): The end of the range of Ayah(s) in a Surah that the post relates to.

             If it's a single Ayah,`fromAyah` and `toAyah` should have the same value.

             If the post belongs to the entire Surah, `fromAyah` and `toAyah` should be left empty Example: 6.
        is_surah (Union[Unset, bool]): Whether the post belongs to the entire Surah. Default: False.
    """

    surah_id: int
    from_ayah: Union[None, Unset, int] = UNSET
    to_ayah: Union[None, Unset, int] = UNSET
    is_surah: Union[Unset, bool] = False

    def to_dict(self) -> dict[str, Any]:
        surah_id = self.surah_id

        from_ayah: Union[None, Unset, int]
        if isinstance(self.from_ayah, Unset):
            from_ayah = UNSET
        else:
            from_ayah = self.from_ayah

        to_ayah: Union[None, Unset, int]
        if isinstance(self.to_ayah, Unset):
            to_ayah = UNSET
        else:
            to_ayah = self.to_ayah

        is_surah = self.is_surah

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "surahId": surah_id,
            }
        )
        if from_ayah is not UNSET:
            field_dict["fromAyah"] = from_ayah
        if to_ayah is not UNSET:
            field_dict["toAyah"] = to_ayah
        if is_surah is not UNSET:
            field_dict["isSurah"] = is_surah

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        surah_id = d.pop("surahId")

        def _parse_from_ayah(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        from_ayah = _parse_from_ayah(d.pop("fromAyah", UNSET))

        def _parse_to_ayah(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        to_ayah = _parse_to_ayah(d.pop("toAyah", UNSET))

        is_surah = d.pop("isSurah", UNSET)

        get_v1_posts_response_200_data_posts_item_references_item = cls(
            surah_id=surah_id,
            from_ayah=from_ayah,
            to_ayah=to_ayah,
            is_surah=is_surah,
        )

        return get_v1_posts_response_200_data_posts_item_references_item
