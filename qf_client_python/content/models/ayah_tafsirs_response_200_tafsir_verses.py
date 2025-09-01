from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.ayah_tafsirs_response_200_tafsir_verses_additional_property import (
        AyahTafsirsResponse200TafsirVersesAdditionalProperty,
    )


T = TypeVar("T", bound="AyahTafsirsResponse200TafsirVerses")


@_attrs_define
class AyahTafsirsResponse200TafsirVerses:
    """Hash map of ayah_key → tafsir-record"""

    additional_properties: dict[
        str, "AyahTafsirsResponse200TafsirVersesAdditionalProperty"
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ayah_tafsirs_response_200_tafsir_verses_additional_property import (
            AyahTafsirsResponse200TafsirVersesAdditionalProperty,
        )

        d = dict(src_dict)
        ayah_tafsirs_response_200_tafsir_verses = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = (
                AyahTafsirsResponse200TafsirVersesAdditionalProperty.from_dict(
                    prop_dict
                )
            )

            additional_properties[prop_name] = additional_property

        ayah_tafsirs_response_200_tafsir_verses.additional_properties = (
            additional_properties
        )
        return ayah_tafsirs_response_200_tafsir_verses

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> "AyahTafsirsResponse200TafsirVersesAdditionalProperty":
        return self.additional_properties[key]

    def __setitem__(
        self, key: str, value: "AyahTafsirsResponse200TafsirVersesAdditionalProperty"
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
