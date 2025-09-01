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
    from ..models.verses_by_rub_el_hizb_number_response_200_verse_audio_file import (
        VersesByRubElHizbNumberResponse200VerseAudioFile,
    )
    from ..models.verses_by_rub_el_hizb_number_response_200_verse_translation import (
        VersesByRubElHizbNumberResponse200VerseTranslation,
    )
    from ..models.verses_by_rub_el_hizb_number_response_200_verse_word import (
        VersesByRubElHizbNumberResponse200VerseWord,
    )


T = TypeVar("T", bound="VersesByRubElHizbNumberResponse200Verse")


@_attrs_define
class VersesByRubElHizbNumberResponse200Verse:
    """
    Example:
        {'id': 1, 'chapter_id': 1, 'verse_number': 1, 'verse_key': '1:1', 'verse_index': 1, 'text_uthmani': 'بِسْمِ
            ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ', 'text_uthmani_simple': 'بسم الله الرحمن الرحيم', 'text_imlaei': 'بِسْمِ
            اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ', 'text_imlaei_simple': 'بسم الله الرحمن الرحيم', 'text_indopak': 'بِسۡمِ اللهِ
            الرَّحۡمٰنِ الرَّحِيۡمِ', 'text_uthmani_tajweed': 'بِسْمِ <tajweed class=ham_wasl>ٱ</tajweed>للَّهِ <tajweed
            class=ham_wasl>ٱ</tajweed><tajweed class=laam_shamsiyah>ل</tajweed>رَّحْمَ<tajweed
            class=madda_normal>ـٰ</tajweed>نِ <tajweed class=ham_wasl>ٱ</tajweed><tajweed
            class=laam_shamsiyah>ل</tajweed>رَّح<tajweed class=madda_permissible>ِي</tajweed>مِ <span class=end>١</span>',
            'juz_number': 1, 'hizb_number': 1, 'rub_number': 1, 'page_number': 1, 'image_url':
            '//c22506.r6.cf1.rackcdn.com/1_1.png', 'image_width': 675, 'words': [{'id': 1, 'position': 1, 'audio_url':
            'wbw/001_001_001.mp3', 'char_type_name': 'word', 'translation': {'text': 'In (the) name', 'language_name':
            'english'}, 'transliteration': {'text': "bis'mi", 'language_name': 'english'}}]}

    Attributes:
        id (int):
        verse_number (int):
        verse_key (str): key of the verse, key is generated using chapter number and ayah number. e.g 1:1 is first ayah
            of first surah.
        juz_number (int):
        hizb_number (int):
        rub_number (int):
        page_number (int): page_number is deprecated, please use `v1_page` instead.
        chapter_id (Union[Unset, int]): Chapter number of this verse
        verse_index (Union[Unset, int]):
        text_uthmani (Union[Unset, str]): Ayah text in Uthmani Script.

            Uthmani script is an old-fashion script used by the third Caliph, Uthman, to produce the first standard quran
            manuscript.
        text_uthmani_simple (Union[Unset, str]): Uthmani script diacritic marks
        text_imlaei (Union[Unset, str]): Ayah text in Imla'ei script.

            Imla'ei script, is the modern Arabic writing style which is currently in use.
        text_imlaei_simple (Union[Unset, str]):
        text_indopak (Union[Unset, str]):
        text_uthmani_tajweed (Union[Unset, str]):
        image_url (Union[Unset, str]):
        image_width (Union[Unset, int]):
        words (Union[Unset, list['VersesByRubElHizbNumberResponse200VerseWord']]):
        audio (Union[Unset, VersesByRubElHizbNumberResponse200VerseAudioFile]):  Example: {'url':
            'https://verses.quran.foundation/AbdulBaset/Mujawwad/mp3/001001.mp3', 'duration': 6, 'format': 'mp3',
            'segments': [[[0, 120, -1], [120, 420, 0], [540, 810, 1], [1350, 1006, 2], [2356, 2454, 3], [4810, 390, -1]]]}.
        translations (Union[Unset, list['VersesByRubElHizbNumberResponse200VerseTranslation']]):
        code_v1 (Union[Unset, str]): Glyphs codes for QCF v1 fonts
        code_v2 (Union[Unset, str]): Glyphs codes for QCF v2 fonts
        v1_page (Union[Unset, int]): Madani Mushaf Page number for v1 font. If `v1_page` value is 2, that means you'll
            use page 2 font file to render this ayah using v1 glyph codes.
        v2_page (Union[Unset, int]): Madani Mushaf Page number for v2 font. If `v2_page` value is 2, that means you'll
            use page 2 font file to render this ayah using v2 glyph codes.
    """

    id: int
    verse_number: int
    verse_key: str
    juz_number: int
    hizb_number: int
    rub_number: int
    page_number: int
    chapter_id: Union[Unset, int] = UNSET
    verse_index: Union[Unset, int] = UNSET
    text_uthmani: Union[Unset, str] = UNSET
    text_uthmani_simple: Union[Unset, str] = UNSET
    text_imlaei: Union[Unset, str] = UNSET
    text_imlaei_simple: Union[Unset, str] = UNSET
    text_indopak: Union[Unset, str] = UNSET
    text_uthmani_tajweed: Union[Unset, str] = UNSET
    image_url: Union[Unset, str] = UNSET
    image_width: Union[Unset, int] = UNSET
    words: Union[Unset, list["VersesByRubElHizbNumberResponse200VerseWord"]] = UNSET
    audio: Union[Unset, "VersesByRubElHizbNumberResponse200VerseAudioFile"] = UNSET
    translations: Union[
        Unset, list["VersesByRubElHizbNumberResponse200VerseTranslation"]
    ] = UNSET
    code_v1: Union[Unset, str] = UNSET
    code_v2: Union[Unset, str] = UNSET
    v1_page: Union[Unset, int] = UNSET
    v2_page: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        verse_number = self.verse_number

        verse_key = self.verse_key

        juz_number = self.juz_number

        hizb_number = self.hizb_number

        rub_number = self.rub_number

        page_number = self.page_number

        chapter_id = self.chapter_id

        verse_index = self.verse_index

        text_uthmani = self.text_uthmani

        text_uthmani_simple = self.text_uthmani_simple

        text_imlaei = self.text_imlaei

        text_imlaei_simple = self.text_imlaei_simple

        text_indopak = self.text_indopak

        text_uthmani_tajweed = self.text_uthmani_tajweed

        image_url = self.image_url

        image_width = self.image_width

        words: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.words, Unset):
            words = []
            for words_item_data in self.words:
                words_item = words_item_data.to_dict()
                words.append(words_item)

        audio: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.audio, Unset):
            audio = self.audio.to_dict()

        translations: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.translations, Unset):
            translations = []
            for translations_item_data in self.translations:
                translations_item = translations_item_data.to_dict()
                translations.append(translations_item)

        code_v1 = self.code_v1

        code_v2 = self.code_v2

        v1_page = self.v1_page

        v2_page = self.v2_page

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "verse_number": verse_number,
                "verse_key": verse_key,
                "juz_number": juz_number,
                "hizb_number": hizb_number,
                "rub_number": rub_number,
                "page_number": page_number,
            }
        )
        if chapter_id is not UNSET:
            field_dict["chapter_id"] = chapter_id
        if verse_index is not UNSET:
            field_dict["verse_index"] = verse_index
        if text_uthmani is not UNSET:
            field_dict["text_uthmani"] = text_uthmani
        if text_uthmani_simple is not UNSET:
            field_dict["text_uthmani_simple"] = text_uthmani_simple
        if text_imlaei is not UNSET:
            field_dict["text_imlaei"] = text_imlaei
        if text_imlaei_simple is not UNSET:
            field_dict["text_imlaei_simple"] = text_imlaei_simple
        if text_indopak is not UNSET:
            field_dict["text_indopak"] = text_indopak
        if text_uthmani_tajweed is not UNSET:
            field_dict["text_uthmani_tajweed"] = text_uthmani_tajweed
        if image_url is not UNSET:
            field_dict["image_url"] = image_url
        if image_width is not UNSET:
            field_dict["image_width"] = image_width
        if words is not UNSET:
            field_dict["words"] = words
        if audio is not UNSET:
            field_dict["audio"] = audio
        if translations is not UNSET:
            field_dict["translations"] = translations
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
        from ..models.verses_by_rub_el_hizb_number_response_200_verse_audio_file import (
            VersesByRubElHizbNumberResponse200VerseAudioFile,
        )
        from ..models.verses_by_rub_el_hizb_number_response_200_verse_translation import (
            VersesByRubElHizbNumberResponse200VerseTranslation,
        )
        from ..models.verses_by_rub_el_hizb_number_response_200_verse_word import (
            VersesByRubElHizbNumberResponse200VerseWord,
        )

        d = dict(src_dict)
        id = d.pop("id")

        verse_number = d.pop("verse_number")

        verse_key = d.pop("verse_key")

        juz_number = d.pop("juz_number")

        hizb_number = d.pop("hizb_number")

        rub_number = d.pop("rub_number")

        page_number = d.pop("page_number")

        chapter_id = d.pop("chapter_id", UNSET)

        verse_index = d.pop("verse_index", UNSET)

        text_uthmani = d.pop("text_uthmani", UNSET)

        text_uthmani_simple = d.pop("text_uthmani_simple", UNSET)

        text_imlaei = d.pop("text_imlaei", UNSET)

        text_imlaei_simple = d.pop("text_imlaei_simple", UNSET)

        text_indopak = d.pop("text_indopak", UNSET)

        text_uthmani_tajweed = d.pop("text_uthmani_tajweed", UNSET)

        image_url = d.pop("image_url", UNSET)

        image_width = d.pop("image_width", UNSET)

        words = []
        _words = d.pop("words", UNSET)
        for words_item_data in _words or []:
            words_item = VersesByRubElHizbNumberResponse200VerseWord.from_dict(
                words_item_data
            )

            words.append(words_item)

        _audio = d.pop("audio", UNSET)
        audio: Union[Unset, VersesByRubElHizbNumberResponse200VerseAudioFile]
        if isinstance(_audio, Unset):
            audio = UNSET
        else:
            audio = VersesByRubElHizbNumberResponse200VerseAudioFile.from_dict(_audio)

        translations = []
        _translations = d.pop("translations", UNSET)
        for translations_item_data in _translations or []:
            translations_item = (
                VersesByRubElHizbNumberResponse200VerseTranslation.from_dict(
                    translations_item_data
                )
            )

            translations.append(translations_item)

        code_v1 = d.pop("code_v1", UNSET)

        code_v2 = d.pop("code_v2", UNSET)

        v1_page = d.pop("v1_page", UNSET)

        v2_page = d.pop("v2_page", UNSET)

        verses_by_rub_el_hizb_number_response_200_verse = cls(
            id=id,
            verse_number=verse_number,
            verse_key=verse_key,
            juz_number=juz_number,
            hizb_number=hizb_number,
            rub_number=rub_number,
            page_number=page_number,
            chapter_id=chapter_id,
            verse_index=verse_index,
            text_uthmani=text_uthmani,
            text_uthmani_simple=text_uthmani_simple,
            text_imlaei=text_imlaei,
            text_imlaei_simple=text_imlaei_simple,
            text_indopak=text_indopak,
            text_uthmani_tajweed=text_uthmani_tajweed,
            image_url=image_url,
            image_width=image_width,
            words=words,
            audio=audio,
            translations=translations,
            code_v1=code_v1,
            code_v2=code_v2,
            v1_page=v1_page,
            v2_page=v2_page,
        )

        verses_by_rub_el_hizb_number_response_200_verse.additional_properties = d
        return verses_by_rub_el_hizb_number_response_200_verse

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
