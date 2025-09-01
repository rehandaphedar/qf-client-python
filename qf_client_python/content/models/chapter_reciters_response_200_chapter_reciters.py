from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChapterRecitersResponse200ChapterReciters")


@_attrs_define
class ChapterRecitersResponse200ChapterReciters:
    """
    Example:
        {'id': 3, 'name': 'Abu Bakr al-Shatri', 'arabic_name': 'أبو بكر الشاطرى', 'relative_path': 'abu_bakr_ash-
            shaatree/', 'format': 'mp3', 'files_size': 1258422528}

    Attributes:
        id (int): Reciter ID
        name (str): Name of reciter in English
        arabic_name (Union[Unset, str]): Reciter name in Arabic
        relative_path (Union[Unset, str]):
        format_ (Union[Unset, str]): Audio files format Default: 'mp3'.
        files_size (Union[Unset, float]): Total size of all audio files in KBs
    """

    id: int
    name: str
    arabic_name: Union[Unset, str] = UNSET
    relative_path: Union[Unset, str] = UNSET
    format_: Union[Unset, str] = "mp3"
    files_size: Union[Unset, float] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        arabic_name = self.arabic_name

        relative_path = self.relative_path

        format_ = self.format_

        files_size = self.files_size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if arabic_name is not UNSET:
            field_dict["arabic_name"] = arabic_name
        if relative_path is not UNSET:
            field_dict["relative_path"] = relative_path
        if format_ is not UNSET:
            field_dict["format"] = format_
        if files_size is not UNSET:
            field_dict["files_size"] = files_size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        arabic_name = d.pop("arabic_name", UNSET)

        relative_path = d.pop("relative_path", UNSET)

        format_ = d.pop("format", UNSET)

        files_size = d.pop("files_size", UNSET)

        chapter_reciters_response_200_chapter_reciters = cls(
            id=id,
            name=name,
            arabic_name=arabic_name,
            relative_path=relative_path,
            format_=format_,
            files_size=files_size,
        )

        chapter_reciters_response_200_chapter_reciters.additional_properties = d
        return chapter_reciters_response_200_chapter_reciters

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
