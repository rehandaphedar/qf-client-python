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
    from ..models.translations_response_200_resource_translated_name import (
        TranslationsResponse200ResourceTranslatedName,
    )


T = TypeVar("T", bound="TranslationsResponse200Resource")


@_attrs_define
class TranslationsResponse200Resource:
    """
    Example:
        {'id': 169, 'name': 'Tafsir Ibn Kathir', 'author_name': 'Hafiz Ibn Kathir', 'slug': 'en-tafsir-ibn-kathir',
            'language_name': 'english', 'translated_name': {'name': 'Tafsir Ibn Kathir', 'language_name': 'english'}}

    Attributes:
        id (Union[Unset, int]):
        name (Union[Unset, str]):
        author_name (Union[Unset, str]):
        slug (Union[Unset, str]):
        language_name (Union[Unset, str]):
        translated_name (Union[Unset, TranslationsResponse200ResourceTranslatedName]):
    """

    id: Union[Unset, int] = UNSET
    name: Union[Unset, str] = UNSET
    author_name: Union[Unset, str] = UNSET
    slug: Union[Unset, str] = UNSET
    language_name: Union[Unset, str] = UNSET
    translated_name: Union[Unset, "TranslationsResponse200ResourceTranslatedName"] = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        author_name = self.author_name

        slug = self.slug

        language_name = self.language_name

        translated_name: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.translated_name, Unset):
            translated_name = self.translated_name.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if author_name is not UNSET:
            field_dict["author_name"] = author_name
        if slug is not UNSET:
            field_dict["slug"] = slug
        if language_name is not UNSET:
            field_dict["language_name"] = language_name
        if translated_name is not UNSET:
            field_dict["translated_name"] = translated_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.translations_response_200_resource_translated_name import (
            TranslationsResponse200ResourceTranslatedName,
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        author_name = d.pop("author_name", UNSET)

        slug = d.pop("slug", UNSET)

        language_name = d.pop("language_name", UNSET)

        _translated_name = d.pop("translated_name", UNSET)
        translated_name: Union[Unset, TranslationsResponse200ResourceTranslatedName]
        if isinstance(_translated_name, Unset):
            translated_name = UNSET
        else:
            translated_name = TranslationsResponse200ResourceTranslatedName.from_dict(
                _translated_name
            )

        translations_response_200_resource = cls(
            id=id,
            name=name,
            author_name=author_name,
            slug=slug,
            language_name=language_name,
            translated_name=translated_name,
        )

        translations_response_200_resource.additional_properties = d
        return translations_response_200_resource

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
