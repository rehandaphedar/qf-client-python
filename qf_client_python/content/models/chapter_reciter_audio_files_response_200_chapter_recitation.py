from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChapterReciterAudioFilesResponse200ChapterRecitation")


@_attrs_define
class ChapterReciterAudioFilesResponse200ChapterRecitation:
    """
    Example:
        {'id': 1, 'chapter_id': 1, 'file_size': 710784, 'format': 'mp3', 'total_files': 1, 'audio_url':
            'https://download.quranicaudio.com/quran/abdullaah_3awwaad_al-juhaynee//001.mp3'}

    Attributes:
        id (Union[Unset, int]): The Id of the audio file
        chapter_id (Union[Unset, int]): The chapter id
        file_size (Union[Unset, int]): The file size in bytes
        format_ (Union[Unset, str]): The format of the file
        total_files (Union[Unset, int]): The total number of files
        audio_url (Union[Unset, str]): The audio file's url
    """

    id: Union[Unset, int] = UNSET
    chapter_id: Union[Unset, int] = UNSET
    file_size: Union[Unset, int] = UNSET
    format_: Union[Unset, str] = UNSET
    total_files: Union[Unset, int] = UNSET
    audio_url: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        chapter_id = self.chapter_id

        file_size = self.file_size

        format_ = self.format_

        total_files = self.total_files

        audio_url = self.audio_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if chapter_id is not UNSET:
            field_dict["chapter_id"] = chapter_id
        if file_size is not UNSET:
            field_dict["file_size"] = file_size
        if format_ is not UNSET:
            field_dict["format"] = format_
        if total_files is not UNSET:
            field_dict["total_files"] = total_files
        if audio_url is not UNSET:
            field_dict["audio_url"] = audio_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        chapter_id = d.pop("chapter_id", UNSET)

        file_size = d.pop("file_size", UNSET)

        format_ = d.pop("format", UNSET)

        total_files = d.pop("total_files", UNSET)

        audio_url = d.pop("audio_url", UNSET)

        chapter_reciter_audio_files_response_200_chapter_recitation = cls(
            id=id,
            chapter_id=chapter_id,
            file_size=file_size,
            format_=format_,
            total_files=total_files,
            audio_url=audio_url,
        )

        chapter_reciter_audio_files_response_200_chapter_recitation.additional_properties = d
        return chapter_reciter_audio_files_response_200_chapter_recitation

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
