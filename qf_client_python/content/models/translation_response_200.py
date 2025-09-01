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
    from ..models.translation_response_200_meta import TranslationResponse200Meta
    from ..models.translation_response_200_translation import (
        TranslationResponse200Translation,
    )


T = TypeVar("T", bound="TranslationResponse200")


@_attrs_define
class TranslationResponse200:
    """
    Attributes:
        translations (list['TranslationResponse200Translation']):
        meta (Union[Unset, TranslationResponse200Meta]):
    """

    translations: list["TranslationResponse200Translation"]
    meta: Union[Unset, "TranslationResponse200Meta"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        translations = []
        for translations_item_data in self.translations:
            translations_item = translations_item_data.to_dict()
            translations.append(translations_item)

        meta: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.meta, Unset):
            meta = self.meta.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "translations": translations,
            }
        )
        if meta is not UNSET:
            field_dict["meta"] = meta

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.translation_response_200_meta import TranslationResponse200Meta
        from ..models.translation_response_200_translation import (
            TranslationResponse200Translation,
        )

        d = dict(src_dict)
        translations = []
        _translations = d.pop("translations")
        for translations_item_data in _translations:
            translations_item = TranslationResponse200Translation.from_dict(
                translations_item_data
            )

            translations.append(translations_item)

        _meta = d.pop("meta", UNSET)
        meta: Union[Unset, TranslationResponse200Meta]
        if isinstance(_meta, Unset):
            meta = UNSET
        else:
            meta = TranslationResponse200Meta.from_dict(_meta)

        translation_response_200 = cls(
            translations=translations,
            meta=meta,
        )

        translation_response_200.additional_properties = d
        return translation_response_200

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
