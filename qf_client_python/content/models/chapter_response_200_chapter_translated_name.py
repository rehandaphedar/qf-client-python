from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ChapterResponse200ChapterTranslatedName")


@_attrs_define
class ChapterResponse200ChapterTranslatedName:
    """
    Example:
        {'language_name': 'english', 'name': 'The Opener'}

    Attributes:
        language_name (str):  Default: 'english'.
        name (str): Name of the resource in specific language.
    """

    name: str
    language_name: str = "english"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        language_name = self.language_name

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "language_name": language_name,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        language_name = d.pop("language_name")

        name = d.pop("name")

        chapter_response_200_chapter_translated_name = cls(
            language_name=language_name,
            name=name,
        )

        chapter_response_200_chapter_translated_name.additional_properties = d
        return chapter_response_200_chapter_translated_name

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
