from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.post_v1_preferences_bulk_body_language_language import (
    PostV1PreferencesBulkBodyLanguageLanguage,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1PreferencesBulkBodyLanguage")


@_attrs_define
class PostV1PreferencesBulkBodyLanguage:
    """
    Attributes:
        language (Union[Unset, PostV1PreferencesBulkBodyLanguageLanguage]):
    """

    language: Union[Unset, PostV1PreferencesBulkBodyLanguageLanguage] = UNSET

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
        language: Union[Unset, PostV1PreferencesBulkBodyLanguageLanguage]
        if isinstance(_language, Unset):
            language = UNSET
        else:
            language = PostV1PreferencesBulkBodyLanguageLanguage(_language)

        post_v1_preferences_bulk_body_language = cls(
            language=language,
        )

        return post_v1_preferences_bulk_body_language
