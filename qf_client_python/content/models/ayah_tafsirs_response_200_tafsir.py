from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.ayah_tafsirs_response_200_tafsir_translated_name import (
        AyahTafsirsResponse200TafsirTranslatedName,
    )
    from ..models.ayah_tafsirs_response_200_tafsir_verses import (
        AyahTafsirsResponse200TafsirVerses,
    )


T = TypeVar("T", bound="AyahTafsirsResponse200Tafsir")


@_attrs_define
class AyahTafsirsResponse200Tafsir:
    """
    Attributes:
        verses (AyahTafsirsResponse200TafsirVerses): Hash map of ayah_key → tafsir-record
        resource_id (int):
        resource_name (str):
        language_id (int):
        slug (str):
        translated_name (AyahTafsirsResponse200TafsirTranslatedName):
        text (str): HTML-formatted tafsir body
    """

    verses: "AyahTafsirsResponse200TafsirVerses"
    resource_id: int
    resource_name: str
    language_id: int
    slug: str
    translated_name: "AyahTafsirsResponse200TafsirTranslatedName"
    text: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        verses = self.verses.to_dict()

        resource_id = self.resource_id

        resource_name = self.resource_name

        language_id = self.language_id

        slug = self.slug

        translated_name = self.translated_name.to_dict()

        text = self.text

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "verses": verses,
                "resource_id": resource_id,
                "resource_name": resource_name,
                "language_id": language_id,
                "slug": slug,
                "translated_name": translated_name,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ayah_tafsirs_response_200_tafsir_translated_name import (
            AyahTafsirsResponse200TafsirTranslatedName,
        )
        from ..models.ayah_tafsirs_response_200_tafsir_verses import (
            AyahTafsirsResponse200TafsirVerses,
        )

        d = dict(src_dict)
        verses = AyahTafsirsResponse200TafsirVerses.from_dict(d.pop("verses"))

        resource_id = d.pop("resource_id")

        resource_name = d.pop("resource_name")

        language_id = d.pop("language_id")

        slug = d.pop("slug")

        translated_name = AyahTafsirsResponse200TafsirTranslatedName.from_dict(
            d.pop("translated_name")
        )

        text = d.pop("text")

        ayah_tafsirs_response_200_tafsir = cls(
            verses=verses,
            resource_id=resource_id,
            resource_name=resource_name,
            language_id=language_id,
            slug=slug,
            translated_name=translated_name,
            text=text,
        )

        ayah_tafsirs_response_200_tafsir.additional_properties = d
        return ayah_tafsirs_response_200_tafsir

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
