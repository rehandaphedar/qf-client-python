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
    from ..models.chapter_recitations_response_200_audio_file import (
        ChapterRecitationsResponse200AudioFile,
    )
    from ..models.chapter_recitations_response_200_pagination import (
        ChapterRecitationsResponse200Pagination,
    )


T = TypeVar("T", bound="ChapterRecitationsResponse200")


@_attrs_define
class ChapterRecitationsResponse200:
    """
    Attributes:
        audio_files (Union[Unset, list['ChapterRecitationsResponse200AudioFile']]):
        pagination (Union[Unset, ChapterRecitationsResponse200Pagination]):  Example: {'per_page': 1, 'current_page': 1,
            'next_page': 2, 'total_pages=': 7, 'total_records=': 7}.
    """

    audio_files: Union[Unset, list["ChapterRecitationsResponse200AudioFile"]] = UNSET
    pagination: Union[Unset, "ChapterRecitationsResponse200Pagination"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audio_files: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.audio_files, Unset):
            audio_files = []
            for audio_files_item_data in self.audio_files:
                audio_files_item = audio_files_item_data.to_dict()
                audio_files.append(audio_files_item)

        pagination: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if audio_files is not UNSET:
            field_dict["audio_files"] = audio_files
        if pagination is not UNSET:
            field_dict["pagination"] = pagination

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chapter_recitations_response_200_audio_file import (
            ChapterRecitationsResponse200AudioFile,
        )
        from ..models.chapter_recitations_response_200_pagination import (
            ChapterRecitationsResponse200Pagination,
        )

        d = dict(src_dict)
        audio_files = []
        _audio_files = d.pop("audio_files", UNSET)
        for audio_files_item_data in _audio_files or []:
            audio_files_item = ChapterRecitationsResponse200AudioFile.from_dict(
                audio_files_item_data
            )

            audio_files.append(audio_files_item)

        _pagination = d.pop("pagination", UNSET)
        pagination: Union[Unset, ChapterRecitationsResponse200Pagination]
        if isinstance(_pagination, Unset):
            pagination = UNSET
        else:
            pagination = ChapterRecitationsResponse200Pagination.from_dict(_pagination)

        chapter_recitations_response_200 = cls(
            audio_files=audio_files,
            pagination=pagination,
        )

        chapter_recitations_response_200.additional_properties = d
        return chapter_recitations_response_200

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
