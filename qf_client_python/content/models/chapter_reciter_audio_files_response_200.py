from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.chapter_reciter_audio_files_response_200_chapter_recitation import (
        ChapterReciterAudioFilesResponse200ChapterRecitation,
    )


T = TypeVar("T", bound="ChapterReciterAudioFilesResponse200")


@_attrs_define
class ChapterReciterAudioFilesResponse200:
    """
    Attributes:
        audio_files (list['ChapterReciterAudioFilesResponse200ChapterRecitation']):
    """

    audio_files: list["ChapterReciterAudioFilesResponse200ChapterRecitation"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audio_files = []
        for audio_files_item_data in self.audio_files:
            audio_files_item = audio_files_item_data.to_dict()
            audio_files.append(audio_files_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "audio_files": audio_files,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chapter_reciter_audio_files_response_200_chapter_recitation import (
            ChapterReciterAudioFilesResponse200ChapterRecitation,
        )

        d = dict(src_dict)
        audio_files = []
        _audio_files = d.pop("audio_files")
        for audio_files_item_data in _audio_files:
            audio_files_item = (
                ChapterReciterAudioFilesResponse200ChapterRecitation.from_dict(
                    audio_files_item_data
                )
            )

            audio_files.append(audio_files_item)

        chapter_reciter_audio_files_response_200 = cls(
            audio_files=audio_files,
        )

        chapter_reciter_audio_files_response_200.additional_properties = d
        return chapter_reciter_audio_files_response_200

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
