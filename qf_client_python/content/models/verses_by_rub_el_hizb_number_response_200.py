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
    from ..models.verses_by_rub_el_hizb_number_response_200_pagination import (
        VersesByRubElHizbNumberResponse200Pagination,
    )
    from ..models.verses_by_rub_el_hizb_number_response_200_verse import (
        VersesByRubElHizbNumberResponse200Verse,
    )


T = TypeVar("T", bound="VersesByRubElHizbNumberResponse200")


@_attrs_define
class VersesByRubElHizbNumberResponse200:
    """
    Attributes:
        verses (Union[Unset, list['VersesByRubElHizbNumberResponse200Verse']]):
        pagination (Union[Unset, VersesByRubElHizbNumberResponse200Pagination]):  Example: {'per_page': 1,
            'current_page': 1, 'next_page': 2, 'total_pages=': 7, 'total_records=': 7}.
    """

    verses: Union[Unset, list["VersesByRubElHizbNumberResponse200Verse"]] = UNSET
    pagination: Union[Unset, "VersesByRubElHizbNumberResponse200Pagination"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        verses: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.verses, Unset):
            verses = []
            for verses_item_data in self.verses:
                verses_item = verses_item_data.to_dict()
                verses.append(verses_item)

        pagination: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if verses is not UNSET:
            field_dict["verses"] = verses
        if pagination is not UNSET:
            field_dict["pagination"] = pagination

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verses_by_rub_el_hizb_number_response_200_pagination import (
            VersesByRubElHizbNumberResponse200Pagination,
        )
        from ..models.verses_by_rub_el_hizb_number_response_200_verse import (
            VersesByRubElHizbNumberResponse200Verse,
        )

        d = dict(src_dict)
        verses = []
        _verses = d.pop("verses", UNSET)
        for verses_item_data in _verses or []:
            verses_item = VersesByRubElHizbNumberResponse200Verse.from_dict(
                verses_item_data
            )

            verses.append(verses_item)

        _pagination = d.pop("pagination", UNSET)
        pagination: Union[Unset, VersesByRubElHizbNumberResponse200Pagination]
        if isinstance(_pagination, Unset):
            pagination = UNSET
        else:
            pagination = VersesByRubElHizbNumberResponse200Pagination.from_dict(
                _pagination
            )

        verses_by_rub_el_hizb_number_response_200 = cls(
            verses=verses,
            pagination=pagination,
        )

        verses_by_rub_el_hizb_number_response_200.additional_properties = d
        return verses_by_rub_el_hizb_number_response_200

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
