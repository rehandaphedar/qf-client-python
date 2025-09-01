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
    from ..models.verses_by_rub_el_hizb_number_response_200_verse_audio_file_segments_item import (
        VersesByRubElHizbNumberResponse200VerseAudioFileSegmentsItem,
    )


T = TypeVar("T", bound="VersesByRubElHizbNumberResponse200VerseAudioFile")


@_attrs_define
class VersesByRubElHizbNumberResponse200VerseAudioFile:
    """
    Example:
        {'url': 'https://verses.quran.foundation/AbdulBaset/Mujawwad/mp3/001001.mp3', 'duration': 6, 'format': 'mp3',
            'segments': [[[0, 120, -1], [120, 420, 0], [540, 810, 1], [1350, 1006, 2], [2356, 2454, 3], [4810, 390, -1]]]}

    Attributes:
        url (Union[Unset, str]):
        duration (Union[Unset, float]):
        format_ (Union[Unset, str]):
        segments (Union[Unset, list['VersesByRubElHizbNumberResponse200VerseAudioFileSegmentsItem']]):
    """

    url: Union[Unset, str] = UNSET
    duration: Union[Unset, float] = UNSET
    format_: Union[Unset, str] = UNSET
    segments: Union[
        Unset, list["VersesByRubElHizbNumberResponse200VerseAudioFileSegmentsItem"]
    ] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        duration = self.duration

        format_ = self.format_

        segments: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.segments, Unset):
            segments = []
            for segments_item_data in self.segments:
                segments_item = segments_item_data.to_dict()
                segments.append(segments_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if url is not UNSET:
            field_dict["url"] = url
        if duration is not UNSET:
            field_dict["duration"] = duration
        if format_ is not UNSET:
            field_dict["format"] = format_
        if segments is not UNSET:
            field_dict["segments"] = segments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verses_by_rub_el_hizb_number_response_200_verse_audio_file_segments_item import (
            VersesByRubElHizbNumberResponse200VerseAudioFileSegmentsItem,
        )

        d = dict(src_dict)
        url = d.pop("url", UNSET)

        duration = d.pop("duration", UNSET)

        format_ = d.pop("format", UNSET)

        segments = []
        _segments = d.pop("segments", UNSET)
        for segments_item_data in _segments or []:
            segments_item = (
                VersesByRubElHizbNumberResponse200VerseAudioFileSegmentsItem.from_dict(
                    segments_item_data
                )
            )

            segments.append(segments_item)

        verses_by_rub_el_hizb_number_response_200_verse_audio_file = cls(
            url=url,
            duration=duration,
            format_=format_,
            segments=segments,
        )

        verses_by_rub_el_hizb_number_response_200_verse_audio_file.additional_properties = d
        return verses_by_rub_el_hizb_number_response_200_verse_audio_file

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
