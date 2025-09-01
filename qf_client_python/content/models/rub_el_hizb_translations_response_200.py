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
    from ..models.rub_el_hizb_translations_response_200_pagination import (
        RubElHizbTranslationsResponse200Pagination,
    )
    from ..models.rub_el_hizb_translations_response_200_translation import (
        RubElHizbTranslationsResponse200Translation,
    )


T = TypeVar("T", bound="RubElHizbTranslationsResponse200")


@_attrs_define
class RubElHizbTranslationsResponse200:
    """
    Attributes:
        translations (Union[Unset, list['RubElHizbTranslationsResponse200Translation']]):
        pagination (Union[Unset, RubElHizbTranslationsResponse200Pagination]):  Example: {'per_page': 1, 'current_page':
            1, 'next_page': 2, 'total_pages=': 7, 'total_records=': 7}.
    """

    translations: Union[Unset, list["RubElHizbTranslationsResponse200Translation"]] = (
        UNSET
    )
    pagination: Union[Unset, "RubElHizbTranslationsResponse200Pagination"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        translations: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.translations, Unset):
            translations = []
            for translations_item_data in self.translations:
                translations_item = translations_item_data.to_dict()
                translations.append(translations_item)

        pagination: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if translations is not UNSET:
            field_dict["translations"] = translations
        if pagination is not UNSET:
            field_dict["pagination"] = pagination

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rub_el_hizb_translations_response_200_pagination import (
            RubElHizbTranslationsResponse200Pagination,
        )
        from ..models.rub_el_hizb_translations_response_200_translation import (
            RubElHizbTranslationsResponse200Translation,
        )

        d = dict(src_dict)
        translations = []
        _translations = d.pop("translations", UNSET)
        for translations_item_data in _translations or []:
            translations_item = RubElHizbTranslationsResponse200Translation.from_dict(
                translations_item_data
            )

            translations.append(translations_item)

        _pagination = d.pop("pagination", UNSET)
        pagination: Union[Unset, RubElHizbTranslationsResponse200Pagination]
        if isinstance(_pagination, Unset):
            pagination = UNSET
        else:
            pagination = RubElHizbTranslationsResponse200Pagination.from_dict(
                _pagination
            )

        rub_el_hizb_translations_response_200 = cls(
            translations=translations,
            pagination=pagination,
        )

        rub_el_hizb_translations_response_200.additional_properties = d
        return rub_el_hizb_translations_response_200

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
