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
    from ..models.ayah_tafsirs_response_200_tafsir import AyahTafsirsResponse200Tafsir


T = TypeVar("T", bound="AyahTafsirsResponse200")


@_attrs_define
class AyahTafsirsResponse200:
    """
    Attributes:
        tafsir (Union[Unset, AyahTafsirsResponse200Tafsir]):
    """

    tafsir: Union[Unset, "AyahTafsirsResponse200Tafsir"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tafsir: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.tafsir, Unset):
            tafsir = self.tafsir.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tafsir is not UNSET:
            field_dict["tafsir"] = tafsir

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ayah_tafsirs_response_200_tafsir import (
            AyahTafsirsResponse200Tafsir,
        )

        d = dict(src_dict)
        _tafsir = d.pop("tafsir", UNSET)
        tafsir: Union[Unset, AyahTafsirsResponse200Tafsir]
        if isinstance(_tafsir, Unset):
            tafsir = UNSET
        else:
            tafsir = AyahTafsirsResponse200Tafsir.from_dict(_tafsir)

        ayah_tafsirs_response_200 = cls(
            tafsir=tafsir,
        )

        ayah_tafsirs_response_200.additional_properties = d
        return ayah_tafsirs_response_200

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
