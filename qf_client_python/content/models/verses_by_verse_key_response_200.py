from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.verses_by_verse_key_response_200_verse import (
        VersesByVerseKeyResponse200Verse,
    )


T = TypeVar("T", bound="VersesByVerseKeyResponse200")


@_attrs_define
class VersesByVerseKeyResponse200:
    """
    Attributes:
        verse (VersesByVerseKeyResponse200Verse):  Example: {'id': 1, 'chapter_id': 1, 'verse_number': 1, 'verse_key':
            '1:1', 'verse_index': 1, 'text_uthmani': 'بِسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ', 'text_uthmani_simple': 'بسم
            الله الرحمن الرحيم', 'text_imlaei': 'بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ', 'text_imlaei_simple': 'بسم الله
            الرحمن الرحيم', 'text_indopak': 'بِسۡمِ اللهِ الرَّحۡمٰنِ الرَّحِيۡمِ', 'text_uthmani_tajweed': 'بِسْمِ <tajweed
            class=ham_wasl>ٱ</tajweed>للَّهِ <tajweed class=ham_wasl>ٱ</tajweed><tajweed
            class=laam_shamsiyah>ل</tajweed>رَّحْمَ<tajweed class=madda_normal>ـٰ</tajweed>نِ <tajweed
            class=ham_wasl>ٱ</tajweed><tajweed class=laam_shamsiyah>ل</tajweed>رَّح<tajweed
            class=madda_permissible>ِي</tajweed>مِ <span class=end>١</span>', 'juz_number': 1, 'hizb_number': 1,
            'rub_number': 1, 'page_number': 1, 'image_url': '//c22506.r6.cf1.rackcdn.com/1_1.png', 'image_width': 675,
            'words': [{'id': 1, 'position': 1, 'audio_url': 'wbw/001_001_001.mp3', 'char_type_name': 'word', 'translation':
            {'text': 'In (the) name', 'language_name': 'english'}, 'transliteration': {'text': "bis'mi", 'language_name':
            'english'}}]}.
    """

    verse: "VersesByVerseKeyResponse200Verse"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        verse = self.verse.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "verse": verse,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verses_by_verse_key_response_200_verse import (
            VersesByVerseKeyResponse200Verse,
        )

        d = dict(src_dict)
        verse = VersesByVerseKeyResponse200Verse.from_dict(d.pop("verse"))

        verses_by_verse_key_response_200 = cls(
            verse=verse,
        )

        verses_by_verse_key_response_200.additional_properties = d
        return verses_by_verse_key_response_200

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
