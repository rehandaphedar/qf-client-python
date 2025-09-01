from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.get_v1_preferences_response_200_data_language_language import (
    GetV1PreferencesResponse200DataLanguageLanguage,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1PreferencesResponse200DataLanguage")


@_attrs_define
class GetV1PreferencesResponse200DataLanguage:
    """
    Attributes:
        language (Union[Unset, GetV1PreferencesResponse200DataLanguageLanguage]):
    """

    language: Union[Unset, GetV1PreferencesResponse200DataLanguageLanguage] = UNSET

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
        language: Union[Unset, GetV1PreferencesResponse200DataLanguageLanguage]
        if isinstance(_language, Unset):
            language = UNSET
        else:
            language = GetV1PreferencesResponse200DataLanguageLanguage(_language)

        get_v1_preferences_response_200_data_language = cls(
            language=language,
        )

        return get_v1_preferences_response_200_data_language
