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
    from ..models.recitation_audio_files_response_200_audio_file import (
        RecitationAudioFilesResponse200AudioFile,
    )
    from ..models.recitation_audio_files_response_200_meta import (
        RecitationAudioFilesResponse200Meta,
    )


T = TypeVar("T", bound="RecitationAudioFilesResponse200")


@_attrs_define
class RecitationAudioFilesResponse200:
    """
    Attributes:
        audio_files (list['RecitationAudioFilesResponse200AudioFile']):
        meta (Union[Unset, RecitationAudioFilesResponse200Meta]):
    """

    audio_files: list["RecitationAudioFilesResponse200AudioFile"]
    meta: Union[Unset, "RecitationAudioFilesResponse200Meta"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audio_files = []
        for audio_files_item_data in self.audio_files:
            audio_files_item = audio_files_item_data.to_dict()
            audio_files.append(audio_files_item)

        meta: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.meta, Unset):
            meta = self.meta.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "audio_files": audio_files,
            }
        )
        if meta is not UNSET:
            field_dict["meta"] = meta

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recitation_audio_files_response_200_audio_file import (
            RecitationAudioFilesResponse200AudioFile,
        )
        from ..models.recitation_audio_files_response_200_meta import (
            RecitationAudioFilesResponse200Meta,
        )

        d = dict(src_dict)
        audio_files = []
        _audio_files = d.pop("audio_files")
        for audio_files_item_data in _audio_files:
            audio_files_item = RecitationAudioFilesResponse200AudioFile.from_dict(
                audio_files_item_data
            )

            audio_files.append(audio_files_item)

        _meta = d.pop("meta", UNSET)
        meta: Union[Unset, RecitationAudioFilesResponse200Meta]
        if isinstance(_meta, Unset):
            meta = UNSET
        else:
            meta = RecitationAudioFilesResponse200Meta.from_dict(_meta)

        recitation_audio_files_response_200 = cls(
            audio_files=audio_files,
            meta=meta,
        )

        recitation_audio_files_response_200.additional_properties = d
        return recitation_audio_files_response_200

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
