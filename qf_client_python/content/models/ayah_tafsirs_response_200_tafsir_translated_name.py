from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AyahTafsirsResponse200TafsirTranslatedName")


@_attrs_define
class AyahTafsirsResponse200TafsirTranslatedName:
    """
    Attributes:
        name (str):
        language_name (str):
    """

    name: str
    language_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        language_name = self.language_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "language_name": language_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        language_name = d.pop("language_name")

        ayah_tafsirs_response_200_tafsir_translated_name = cls(
            name=name,
            language_name=language_name,
        )

        ayah_tafsirs_response_200_tafsir_translated_name.additional_properties = d
        return ayah_tafsirs_response_200_tafsir_translated_name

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
