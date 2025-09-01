from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.rub_el_hizb_recitations_response_200_audio_file import (
        RubElHizbRecitationsResponse200AudioFile,
    )
    from ..models.rub_el_hizb_recitations_response_200_pagination import (
        RubElHizbRecitationsResponse200Pagination,
    )


T = TypeVar("T", bound="RubElHizbRecitationsResponse200")


@_attrs_define
class RubElHizbRecitationsResponse200:
    """
    Attributes:
        audio_files (list['RubElHizbRecitationsResponse200AudioFile']):
        pagination (RubElHizbRecitationsResponse200Pagination):  Example: {'per_page': 1, 'current_page': 1,
            'next_page': 2, 'total_pages=': 7, 'total_records=': 7}.
    """

    audio_files: list["RubElHizbRecitationsResponse200AudioFile"]
    pagination: "RubElHizbRecitationsResponse200Pagination"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audio_files = []
        for audio_files_item_data in self.audio_files:
            audio_files_item = audio_files_item_data.to_dict()
            audio_files.append(audio_files_item)

        pagination = self.pagination.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "audio_files": audio_files,
                "pagination": pagination,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rub_el_hizb_recitations_response_200_audio_file import (
            RubElHizbRecitationsResponse200AudioFile,
        )
        from ..models.rub_el_hizb_recitations_response_200_pagination import (
            RubElHizbRecitationsResponse200Pagination,
        )

        d = dict(src_dict)
        audio_files = []
        _audio_files = d.pop("audio_files")
        for audio_files_item_data in _audio_files:
            audio_files_item = RubElHizbRecitationsResponse200AudioFile.from_dict(
                audio_files_item_data
            )

            audio_files.append(audio_files_item)

        pagination = RubElHizbRecitationsResponse200Pagination.from_dict(
            d.pop("pagination")
        )

        rub_el_hizb_recitations_response_200 = cls(
            audio_files=audio_files,
            pagination=pagination,
        )

        rub_el_hizb_recitations_response_200.additional_properties = d
        return rub_el_hizb_recitations_response_200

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
