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
    from ..models.languages_language_translated_name import (
        LanguagesLanguageTranslatedName,
    )


T = TypeVar("T", bound="LanguagesLanguage")


@_attrs_define
class LanguagesLanguage:
    """
    Example:
        {'id': 1, 'name': 'English', 'native_name': 'English', 'iso_code': 'en', 'direction': 'ltr', 'translated_names':
            [{'name': 'انگریزی', 'language_name': 'Urdu'}]}

    Attributes:
        id (Union[Unset, float]):
        name (Union[Unset, str]):
        native_name (Union[Unset, str]):
        iso_code (Union[Unset, str]): iso code of the language, you'll pass this code in api calls for fetching content
            in specific language.
        direction (Union[Unset, str]):
        translated_names (Union[Unset, list['LanguagesLanguageTranslatedName']]):
    """

    id: Union[Unset, float] = UNSET
    name: Union[Unset, str] = UNSET
    native_name: Union[Unset, str] = UNSET
    iso_code: Union[Unset, str] = UNSET
    direction: Union[Unset, str] = UNSET
    translated_names: Union[Unset, list["LanguagesLanguageTranslatedName"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        native_name = self.native_name

        iso_code = self.iso_code

        direction = self.direction

        translated_names: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.translated_names, Unset):
            translated_names = []
            for translated_names_item_data in self.translated_names:
                translated_names_item = translated_names_item_data.to_dict()
                translated_names.append(translated_names_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if native_name is not UNSET:
            field_dict["native_name"] = native_name
        if iso_code is not UNSET:
            field_dict["iso_code"] = iso_code
        if direction is not UNSET:
            field_dict["direction"] = direction
        if translated_names is not UNSET:
            field_dict["translated_names"] = translated_names

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.languages_language_translated_name import (
            LanguagesLanguageTranslatedName,
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        native_name = d.pop("native_name", UNSET)

        iso_code = d.pop("iso_code", UNSET)

        direction = d.pop("direction", UNSET)

        translated_names = []
        _translated_names = d.pop("translated_names", UNSET)
        for translated_names_item_data in _translated_names or []:
            translated_names_item = LanguagesLanguageTranslatedName.from_dict(
                translated_names_item_data
            )

            translated_names.append(translated_names_item)

        languages_language = cls(
            id=id,
            name=name,
            native_name=native_name,
            iso_code=iso_code,
            direction=direction,
            translated_names=translated_names,
        )

        languages_language.additional_properties = d
        return languages_language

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
