from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.get_v1_preferences_response_200_data_quran_reader_styles_mushaf_lines import (
    GetV1PreferencesResponse200DataQuranReaderStylesMushafLines,
)
from ..models.get_v1_preferences_response_200_data_quran_reader_styles_quran_font import (
    GetV1PreferencesResponse200DataQuranReaderStylesQuranFont,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1PreferencesResponse200DataQuranReaderStyles")


@_attrs_define
class GetV1PreferencesResponse200DataQuranReaderStyles:
    """
    Attributes:
        tafsir_font_scale (int):  Example: 3.
        quran_text_font_scale (int):  Example: 3.
        translation_font_scale (int):  Example: 3.
        word_by_word_font_scale (int):  Example: 3.
        quran_font (Union[Unset, GetV1PreferencesResponse200DataQuranReaderStylesQuranFont]):  Example: code_v1.
        mushaf_lines (Union[Unset, GetV1PreferencesResponse200DataQuranReaderStylesMushafLines]):  Example: 16_lines.
    """

    tafsir_font_scale: int
    quran_text_font_scale: int
    translation_font_scale: int
    word_by_word_font_scale: int
    quran_font: Union[
        Unset, GetV1PreferencesResponse200DataQuranReaderStylesQuranFont
    ] = UNSET
    mushaf_lines: Union[
        Unset, GetV1PreferencesResponse200DataQuranReaderStylesMushafLines
    ] = UNSET

    def to_dict(self) -> dict[str, Any]:
        tafsir_font_scale = self.tafsir_font_scale

        quran_text_font_scale = self.quran_text_font_scale

        translation_font_scale = self.translation_font_scale

        word_by_word_font_scale = self.word_by_word_font_scale

        quran_font: Union[Unset, str] = UNSET
        if not isinstance(self.quran_font, Unset):
            quran_font = self.quran_font.value

        mushaf_lines: Union[Unset, str] = UNSET
        if not isinstance(self.mushaf_lines, Unset):
            mushaf_lines = self.mushaf_lines.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "tafsirFontScale": tafsir_font_scale,
                "quranTextFontScale": quran_text_font_scale,
                "translationFontScale": translation_font_scale,
                "wordByWordFontScale": word_by_word_font_scale,
            }
        )
        if quran_font is not UNSET:
            field_dict["quranFont"] = quran_font
        if mushaf_lines is not UNSET:
            field_dict["mushafLines"] = mushaf_lines

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tafsir_font_scale = d.pop("tafsirFontScale")

        quran_text_font_scale = d.pop("quranTextFontScale")

        translation_font_scale = d.pop("translationFontScale")

        word_by_word_font_scale = d.pop("wordByWordFontScale")

        _quran_font = d.pop("quranFont", UNSET)
        quran_font: Union[
            Unset, GetV1PreferencesResponse200DataQuranReaderStylesQuranFont
        ]
        if isinstance(_quran_font, Unset):
            quran_font = UNSET
        else:
            quran_font = GetV1PreferencesResponse200DataQuranReaderStylesQuranFont(
                _quran_font
            )

        _mushaf_lines = d.pop("mushafLines", UNSET)
        mushaf_lines: Union[
            Unset, GetV1PreferencesResponse200DataQuranReaderStylesMushafLines
        ]
        if isinstance(_mushaf_lines, Unset):
            mushaf_lines = UNSET
        else:
            mushaf_lines = GetV1PreferencesResponse200DataQuranReaderStylesMushafLines(
                _mushaf_lines
            )

        get_v1_preferences_response_200_data_quran_reader_styles = cls(
            tafsir_font_scale=tafsir_font_scale,
            quran_text_font_scale=quran_text_font_scale,
            translation_font_scale=translation_font_scale,
            word_by_word_font_scale=word_by_word_font_scale,
            quran_font=quran_font,
            mushaf_lines=mushaf_lines,
        )

        return get_v1_preferences_response_200_data_quran_reader_styles
