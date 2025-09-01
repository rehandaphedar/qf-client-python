from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.verses_by_rub_el_hizb_number_response_404_type import (
    VersesByRubElHizbNumberResponse404Type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="VersesByRubElHizbNumberResponse404")


@_attrs_define
class VersesByRubElHizbNumberResponse404:
    """
    Attributes:
        message (Union[Unset, str]):
        type_ (Union[Unset, VersesByRubElHizbNumberResponse404Type]):
        success (Union[Unset, bool]):
    """

    message: Union[Unset, str] = UNSET
    type_: Union[Unset, VersesByRubElHizbNumberResponse404Type] = UNSET
    success: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        type_: Union[Unset, str] = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        success = self.success

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if message is not UNSET:
            field_dict["message"] = message
        if type_ is not UNSET:
            field_dict["type"] = type_
        if success is not UNSET:
            field_dict["success"] = success

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: Union[Unset, VersesByRubElHizbNumberResponse404Type]
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = VersesByRubElHizbNumberResponse404Type(_type_)

        success = d.pop("success", UNSET)

        verses_by_rub_el_hizb_number_response_404 = cls(
            message=message,
            type_=type_,
            success=success,
        )

        verses_by_rub_el_hizb_number_response_404.additional_properties = d
        return verses_by_rub_el_hizb_number_response_404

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
