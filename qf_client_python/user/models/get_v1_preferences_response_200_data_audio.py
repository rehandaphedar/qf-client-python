from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1PreferencesResponse200DataAudio")


@_attrs_define
class GetV1PreferencesResponse200DataAudio:
    """
    Attributes:
        reciter (int):  Example: 7.
        playback_rate (Union[Unset, float]):  Example: 1.
        show_tooltip_when_playing_audio (Union[Unset, bool]):  Example: True.
        enable_auto_scrolling (Union[Unset, bool]):  Example: True.
    """

    reciter: int
    playback_rate: Union[Unset, float] = UNSET
    show_tooltip_when_playing_audio: Union[Unset, bool] = UNSET
    enable_auto_scrolling: Union[Unset, bool] = UNSET

    def to_dict(self) -> dict[str, Any]:
        reciter = self.reciter

        playback_rate = self.playback_rate

        show_tooltip_when_playing_audio = self.show_tooltip_when_playing_audio

        enable_auto_scrolling = self.enable_auto_scrolling

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reciter": reciter,
            }
        )
        if playback_rate is not UNSET:
            field_dict["playbackRate"] = playback_rate
        if show_tooltip_when_playing_audio is not UNSET:
            field_dict["showTooltipWhenPlayingAudio"] = show_tooltip_when_playing_audio
        if enable_auto_scrolling is not UNSET:
            field_dict["enableAutoScrolling"] = enable_auto_scrolling

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reciter = d.pop("reciter")

        playback_rate = d.pop("playbackRate", UNSET)

        show_tooltip_when_playing_audio = d.pop("showTooltipWhenPlayingAudio", UNSET)

        enable_auto_scrolling = d.pop("enableAutoScrolling", UNSET)

        get_v1_preferences_response_200_data_audio = cls(
            reciter=reciter,
            playback_rate=playback_rate,
            show_tooltip_when_playing_audio=show_tooltip_when_playing_audio,
            enable_auto_scrolling=enable_auto_scrolling,
        )

        return get_v1_preferences_response_200_data_audio
