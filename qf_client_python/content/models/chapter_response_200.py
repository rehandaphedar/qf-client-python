from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chapter_response_200_chapter import ChapterResponse200Chapter


T = TypeVar("T", bound="ChapterResponse200")


@_attrs_define
class ChapterResponse200:
    """
    Attributes:
        chapter (Union[Unset, ChapterResponse200Chapter]):  Example: {'id': 1, 'revelation_place': 'makkah',
            'revelation_order': 5, 'bismillah_pre': False, 'name_complex': 'Al-Fātiĥah', 'name_arabic': 'الفاتحة',
            'verses_count': 7, 'pages': [1, 1], 'translated_name': {'language_name': 'english', 'name': 'The Opener'}}.
    """

    chapter: Union[Unset, "ChapterResponse200Chapter"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chapter: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.chapter, Unset):
            chapter = self.chapter.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if chapter is not UNSET:
            field_dict["chapter"] = chapter

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chapter_response_200_chapter import ChapterResponse200Chapter

        d = dict(src_dict)
        _chapter = d.pop("chapter", UNSET)
        chapter: Union[Unset, ChapterResponse200Chapter]
        if isinstance(_chapter, Unset):
            chapter = UNSET
        else:
            chapter = ChapterResponse200Chapter.from_dict(_chapter)

        chapter_response_200 = cls(
            chapter=chapter,
        )

        chapter_response_200.additional_properties = d
        return chapter_response_200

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
