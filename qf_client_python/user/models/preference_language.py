from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.preference_language_language import PreferenceLanguageLanguage
from ..types import UNSET, Unset

T = TypeVar("T", bound="PreferenceLanguage")


@_attrs_define
class PreferenceLanguage:
    """
    Attributes:
        language (Union[Unset, PreferenceLanguageLanguage]):
    """

    language: Union[Unset, PreferenceLanguageLanguage] = UNSET

    def to_dict(self) -> dict[str, Any]:
        language: Union[Unset, str] = UNSET
        if not isinstance(self.language, Unset):
            language = self.language.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if language is not UNSET:
            field_dict["language"] = language

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _language = d.pop("language", UNSET)
        language: Union[Unset, PreferenceLanguageLanguage]
        if isinstance(_language, Unset):
            language = UNSET
        else:
            language = PreferenceLanguageLanguage(_language)

        preference_language = cls(
            language=language,
        )

        return preference_language
