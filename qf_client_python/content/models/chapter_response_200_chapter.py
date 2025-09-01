from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chapter_response_200_chapter_translated_name import (
        ChapterResponse200ChapterTranslatedName,
    )


T = TypeVar("T", bound="ChapterResponse200Chapter")


@_attrs_define
class ChapterResponse200Chapter:
    """
    Example:
        {'id': 1, 'revelation_place': 'makkah', 'revelation_order': 5, 'bismillah_pre': False, 'name_complex': 'Al-
            Fātiĥah', 'name_arabic': 'الفاتحة', 'verses_count': 7, 'pages': [1, 1], 'translated_name': {'language_name':
            'english', 'name': 'The Opener'}}

    Attributes:
        translated_name (ChapterResponse200ChapterTranslatedName):  Example: {'language_name': 'english', 'name': 'The
            Opener'}.
        id (Union[Unset, int]):
        revelation_place (Union[Unset, str]):
        revelation_order (Union[Unset, int]):
        bismillah_pre (Union[Unset, bool]):
        name_complex (Union[Unset, str]):
        name_arabic (Union[Unset, str]):
        verses_count (Union[Unset, int]):
        pages (Union[Unset, list[int]]):
    """

    translated_name: "ChapterResponse200ChapterTranslatedName"
    id: Union[Unset, int] = UNSET
    revelation_place: Union[Unset, str] = UNSET
    revelation_order: Union[Unset, int] = UNSET
    bismillah_pre: Union[Unset, bool] = UNSET
    name_complex: Union[Unset, str] = UNSET
    name_arabic: Union[Unset, str] = UNSET
    verses_count: Union[Unset, int] = UNSET
    pages: Union[Unset, list[int]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        translated_name = self.translated_name.to_dict()

        id = self.id

        revelation_place = self.revelation_place

        revelation_order = self.revelation_order

        bismillah_pre = self.bismillah_pre

        name_complex = self.name_complex

        name_arabic = self.name_arabic

        verses_count = self.verses_count

        pages: Union[Unset, list[int]] = UNSET
        if not isinstance(self.pages, Unset):
            pages = self.pages

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "translated_name": translated_name,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if revelation_place is not UNSET:
            field_dict["revelation_place"] = revelation_place
        if revelation_order is not UNSET:
            field_dict["revelation_order"] = revelation_order
        if bismillah_pre is not UNSET:
            field_dict["bismillah_pre"] = bismillah_pre
        if name_complex is not UNSET:
            field_dict["name_complex"] = name_complex
        if name_arabic is not UNSET:
            field_dict["name_arabic"] = name_arabic
        if verses_count is not UNSET:
            field_dict["verses_count"] = verses_count
        if pages is not UNSET:
            field_dict["pages"] = pages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chapter_response_200_chapter_translated_name import (
            ChapterResponse200ChapterTranslatedName,
        )

        d = dict(src_dict)
        translated_name = ChapterResponse200ChapterTranslatedName.from_dict(
            d.pop("translated_name")
        )

        id = d.pop("id", UNSET)

        revelation_place = d.pop("revelation_place", UNSET)

        revelation_order = d.pop("revelation_order", UNSET)

        bismillah_pre = d.pop("bismillah_pre", UNSET)

        name_complex = d.pop("name_complex", UNSET)

        name_arabic = d.pop("name_arabic", UNSET)

        verses_count = d.pop("verses_count", UNSET)

        pages = cast(list[int], d.pop("pages", UNSET))

        chapter_response_200_chapter = cls(
            translated_name=translated_name,
            id=id,
            revelation_place=revelation_place,
            revelation_order=revelation_order,
            bismillah_pre=bismillah_pre,
            name_complex=name_complex,
            name_arabic=name_arabic,
            verses_count=verses_count,
            pages=pages,
        )

        chapter_response_200_chapter.additional_properties = d
        return chapter_response_200_chapter

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
