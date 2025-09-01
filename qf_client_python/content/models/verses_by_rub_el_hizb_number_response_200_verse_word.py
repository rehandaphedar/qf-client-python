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
    from ..models.verses_by_rub_el_hizb_number_response_200_verse_word_translation import (
        VersesByRubElHizbNumberResponse200VerseWordTranslation,
    )
    from ..models.verses_by_rub_el_hizb_number_response_200_verse_word_transliteration import (
        VersesByRubElHizbNumberResponse200VerseWordTransliteration,
    )


T = TypeVar("T", bound="VersesByRubElHizbNumberResponse200VerseWord")


@_attrs_define
class VersesByRubElHizbNumberResponse200VerseWord:
    """
    Example:
        {'id': 1, 'position': 1, 'text_uthmani': 'بِسْمِ', 'text_indopak': 'بِسۡمِ', 'text_imlaei': 'بِسْمِ',
            'verse_key': '1:1', 'page_number': 1, 'line_number': 2, 'audio_url': 'wbw/001_001_001.mp3', 'location': '1:1:1',
            'char_type_name': 'word', 'code_v1': '&#xfb51;', 'translation': {'text': 'In (the) name', 'language_name':
            'english'}, 'transliteration': {'text': "bis'mi", 'language_name': 'english'}}

    Attributes:
        position (int): Word position within ayah
        audio_url (str):
        char_type_name (str):
        translation (VersesByRubElHizbNumberResponse200VerseWordTranslation):
        transliteration (VersesByRubElHizbNumberResponse200VerseWordTransliteration):
        id (Union[Unset, int]):
        text_uthmani (Union[Unset, str]): Word text in Uthmanic script
        text_indopak (Union[Unset, str]):
        text_imlaei (Union[Unset, str]): Word text in simple/Imlaei script
        verse_key (Union[Unset, str]):
        page_number (Union[Unset, int]): page_number is deprecated, please use `v1_page` instead.
        line_number (Union[Unset, int]): Line number in the Mushaf for this word
        location (Union[Unset, str]):
        code_v1 (Union[Unset, str]): glyph code that you can use to render the word using QCF  v1 font.
        code_v2 (Union[Unset, str]): glyph code that you can use to render the word using QCF  v2 font.
        v1_page (Union[Unset, int]): Madani Mushaf Page number for v1 font. If `v1_page` value is 2, that means you'll
            use page 2 font file to render this word using v1 glyph codes.
        v2_page (Union[Unset, int]): Madani Mushaf Page number for v2 font. If `v2_page` value is 2, that means you'll
            use page 2 font file to render this ayah using v2 glyph codes.
    """

    position: int
    audio_url: str
    char_type_name: str
    translation: "VersesByRubElHizbNumberResponse200VerseWordTranslation"
    transliteration: "VersesByRubElHizbNumberResponse200VerseWordTransliteration"
    id: Union[Unset, int] = UNSET
    text_uthmani: Union[Unset, str] = UNSET
    text_indopak: Union[Unset, str] = UNSET
    text_imlaei: Union[Unset, str] = UNSET
    verse_key: Union[Unset, str] = UNSET
    page_number: Union[Unset, int] = UNSET
    line_number: Union[Unset, int] = UNSET
    location: Union[Unset, str] = UNSET
    code_v1: Union[Unset, str] = UNSET
    code_v2: Union[Unset, str] = UNSET
    v1_page: Union[Unset, int] = UNSET
    v2_page: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        position = self.position

        audio_url = self.audio_url

        char_type_name = self.char_type_name

        translation = self.translation.to_dict()

        transliteration = self.transliteration.to_dict()

        id = self.id

        text_uthmani = self.text_uthmani

        text_indopak = self.text_indopak

        text_imlaei = self.text_imlaei

        verse_key = self.verse_key

        page_number = self.page_number

        line_number = self.line_number

        location = self.location

        code_v1 = self.code_v1

        code_v2 = self.code_v2

        v1_page = self.v1_page

        v2_page = self.v2_page

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "position": position,
                "audio_url": audio_url,
                "char_type_name": char_type_name,
                "translation": translation,
                "transliteration": transliteration,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if text_uthmani is not UNSET:
            field_dict["text_uthmani"] = text_uthmani
        if text_indopak is not UNSET:
            field_dict["text_indopak"] = text_indopak
        if text_imlaei is not UNSET:
            field_dict["text_imlaei"] = text_imlaei
        if verse_key is not UNSET:
            field_dict["verse_key"] = verse_key
        if page_number is not UNSET:
            field_dict["page_number"] = page_number
        if line_number is not UNSET:
            field_dict["line_number"] = line_number
        if location is not UNSET:
            field_dict["location"] = location
        if code_v1 is not UNSET:
            field_dict["code_v1"] = code_v1
        if code_v2 is not UNSET:
            field_dict["code_v2"] = code_v2
        if v1_page is not UNSET:
            field_dict["v1_page"] = v1_page
        if v2_page is not UNSET:
            field_dict["v2_page"] = v2_page

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verses_by_rub_el_hizb_number_response_200_verse_word_translation import (
            VersesByRubElHizbNumberResponse200VerseWordTranslation,
        )
        from ..models.verses_by_rub_el_hizb_number_response_200_verse_word_transliteration import (
            VersesByRubElHizbNumberResponse200VerseWordTransliteration,
        )

        d = dict(src_dict)
        position = d.pop("position")

        audio_url = d.pop("audio_url")

        char_type_name = d.pop("char_type_name")

        translation = VersesByRubElHizbNumberResponse200VerseWordTranslation.from_dict(
            d.pop("translation")
        )

        transliteration = (
            VersesByRubElHizbNumberResponse200VerseWordTransliteration.from_dict(
                d.pop("transliteration")
            )
        )

        id = d.pop("id", UNSET)

        text_uthmani = d.pop("text_uthmani", UNSET)

        text_indopak = d.pop("text_indopak", UNSET)

        text_imlaei = d.pop("text_imlaei", UNSET)

        verse_key = d.pop("verse_key", UNSET)

        page_number = d.pop("page_number", UNSET)

        line_number = d.pop("line_number", UNSET)

        location = d.pop("location", UNSET)

        code_v1 = d.pop("code_v1", UNSET)

        code_v2 = d.pop("code_v2", UNSET)

        v1_page = d.pop("v1_page", UNSET)

        v2_page = d.pop("v2_page", UNSET)

        verses_by_rub_el_hizb_number_response_200_verse_word = cls(
            position=position,
            audio_url=audio_url,
            char_type_name=char_type_name,
            translation=translation,
            transliteration=transliteration,
            id=id,
            text_uthmani=text_uthmani,
            text_indopak=text_indopak,
            text_imlaei=text_imlaei,
            verse_key=verse_key,
            page_number=page_number,
            line_number=line_number,
            location=location,
            code_v1=code_v1,
            code_v2=code_v2,
            v1_page=v1_page,
            v2_page=v2_page,
        )

        verses_by_rub_el_hizb_number_response_200_verse_word.additional_properties = d
        return verses_by_rub_el_hizb_number_response_200_verse_word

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
