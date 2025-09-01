from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VerseMediaResponse200")


@_attrs_define
class VerseMediaResponse200:
    """
    Attributes:
        id (Union[Unset, float]):
        name (Union[Unset, str]):
        author_name (Union[Unset, str]):
        language_name (Union[Unset, str]):
    """

    id: Union[Unset, float] = UNSET
    name: Union[Unset, str] = UNSET
    author_name: Union[Unset, str] = UNSET
    language_name: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        author_name = self.author_name

        language_name = self.language_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if author_name is not UNSET:
            field_dict["author_name"] = author_name
        if language_name is not UNSET:
            field_dict["language_name"] = language_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        author_name = d.pop("author_name", UNSET)

        language_name = d.pop("language_name", UNSET)

        verse_media_response_200 = cls(
            id=id,
            name=name,
            author_name=author_name,
            language_name=language_name,
        )

        verse_media_response_200.additional_properties = d
        return verse_media_response_200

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
