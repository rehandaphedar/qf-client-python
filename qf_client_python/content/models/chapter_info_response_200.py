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
    from ..models.chapter_info_response_200_chapter_info import (
        ChapterInfoResponse200ChapterInfo,
    )


T = TypeVar("T", bound="ChapterInfoResponse200")


@_attrs_define
class ChapterInfoResponse200:
    r"""
    Attributes:
        chapter_info (Union[Unset, ChapterInfoResponse200ChapterInfo]):  Example: {'chapter_id': 1, 'text':
            '<h2>Name</h2>\n<p>This Surah is named Al-Fatihah because of its subject-matter. Fatihah is that which opens a
            subject or a book or any other thing. In other words, Al-Fatihah is a sort of preface.</p>...', 'short_text':
            'This Surah is named Al-Fatihah because of its subject-matter. Fatihah is that which opens a subject or a book
            or any other thing. In other words, Al-Fatihah is a sort of preface.', 'language_name': 'English', 'source':
            "Sayyid Abul Ala Maududi - Tafhim al-Qur'an - The Meaning of the Quran"}.
    """

    chapter_info: Union[Unset, "ChapterInfoResponse200ChapterInfo"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chapter_info: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.chapter_info, Unset):
            chapter_info = self.chapter_info.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if chapter_info is not UNSET:
            field_dict["chapter_info"] = chapter_info

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chapter_info_response_200_chapter_info import (
            ChapterInfoResponse200ChapterInfo,
        )

        d = dict(src_dict)
        _chapter_info = d.pop("chapter_info", UNSET)
        chapter_info: Union[Unset, ChapterInfoResponse200ChapterInfo]
        if isinstance(_chapter_info, Unset):
            chapter_info = UNSET
        else:
            chapter_info = ChapterInfoResponse200ChapterInfo.from_dict(_chapter_info)

        chapter_info_response_200 = cls(
            chapter_info=chapter_info,
        )

        chapter_info_response_200.additional_properties = d
        return chapter_info_response_200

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
