from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VersesByRubElHizbNumberResponse200Pagination")


@_attrs_define
class VersesByRubElHizbNumberResponse200Pagination:
    """
    Example:
        {'per_page': 1, 'current_page': 1, 'next_page': 2, 'total_pages=': 7, 'total_records=': 7}

    Attributes:
        per_page (Union[Unset, int]): Entries per api call
        current_page (Union[Unset, int]):
        next_page (Union[Unset, int]): Next page in paginated result
        total_pages (Union[Unset, int]): Total number of pages
        total_records (Union[Unset, int]):
    """

    per_page: Union[Unset, int] = UNSET
    current_page: Union[Unset, int] = UNSET
    next_page: Union[Unset, int] = UNSET
    total_pages: Union[Unset, int] = UNSET
    total_records: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        per_page = self.per_page

        current_page = self.current_page

        next_page = self.next_page

        total_pages = self.total_pages

        total_records = self.total_records

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if per_page is not UNSET:
            field_dict["per_page"] = per_page
        if current_page is not UNSET:
            field_dict["current_page"] = current_page
        if next_page is not UNSET:
            field_dict["next_page"] = next_page
        if total_pages is not UNSET:
            field_dict["total_pages="] = total_pages
        if total_records is not UNSET:
            field_dict["total_records="] = total_records

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        per_page = d.pop("per_page", UNSET)

        current_page = d.pop("current_page", UNSET)

        next_page = d.pop("next_page", UNSET)

        total_pages = d.pop("total_pages=", UNSET)

        total_records = d.pop("total_records=", UNSET)

        verses_by_rub_el_hizb_number_response_200_pagination = cls(
            per_page=per_page,
            current_page=current_page,
            next_page=next_page,
            total_pages=total_pages,
            total_records=total_records,
        )

        verses_by_rub_el_hizb_number_response_200_pagination.additional_properties = d
        return verses_by_rub_el_hizb_number_response_200_pagination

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
