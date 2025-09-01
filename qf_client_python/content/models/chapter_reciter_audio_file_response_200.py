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
    from ..models.chapter_reciter_audio_file_response_200_chapter_recitation import (
        ChapterReciterAudioFileResponse200ChapterRecitation,
    )


T = TypeVar("T", bound="ChapterReciterAudioFileResponse200")


@_attrs_define
class ChapterReciterAudioFileResponse200:
    """
    Attributes:
        audio_file (Union[Unset, ChapterReciterAudioFileResponse200ChapterRecitation]):  Example: {'id': 1,
            'chapter_id': 1, 'file_size': 710784, 'format': 'mp3', 'total_files': 1, 'audio_url':
            'https://download.quranicaudio.com/quran/abdullaah_3awwaad_al-juhaynee//001.mp3'}.
    """

    audio_file: Union[Unset, "ChapterReciterAudioFileResponse200ChapterRecitation"] = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audio_file: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.audio_file, Unset):
            audio_file = self.audio_file.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if audio_file is not UNSET:
            field_dict["audio_file"] = audio_file

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chapter_reciter_audio_file_response_200_chapter_recitation import (
            ChapterReciterAudioFileResponse200ChapterRecitation,
        )

        d = dict(src_dict)
        _audio_file = d.pop("audio_file", UNSET)
        audio_file: Union[Unset, ChapterReciterAudioFileResponse200ChapterRecitation]
        if isinstance(_audio_file, Unset):
            audio_file = UNSET
        else:
            audio_file = ChapterReciterAudioFileResponse200ChapterRecitation.from_dict(
                _audio_file
            )

        chapter_reciter_audio_file_response_200 = cls(
            audio_file=audio_file,
        )

        chapter_reciter_audio_file_response_200.additional_properties = d
        return chapter_reciter_audio_file_response_200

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
