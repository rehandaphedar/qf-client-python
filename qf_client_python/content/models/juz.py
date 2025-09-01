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
    from ..models.juz_verse_mapping import JuzVerseMapping


T = TypeVar("T", bound="Juz")


@_attrs_define
class Juz:
    """
    Example:
        {'juz_number': 1, 'first_verse_id': 1, 'last_verse_id': 148, 'verses_count': 148, 'verse_mapping': {'1': '1-7',
            '2': '1-141'}}

    Attributes:
        verse_mapping (JuzVerseMapping): Mapping of surah and range of ayah each juz has.

            verse_mapping: {"1: "1-7", "2": "1-141"}

            means this juz has 1-7 ayah of first surah, then 1-141 ayah of second surah.
        id (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        first_verse_id (Union[Unset, int]): Id of the first ayah in this juz.
        last_verse_id (Union[Unset, int]): Id of the last ayah in this juz.
        verses_count (Union[Unset, int]): total verses in this juz
    """

    verse_mapping: "JuzVerseMapping"
    id: Union[Unset, int] = UNSET
    juz_number: Union[Unset, int] = UNSET
    first_verse_id: Union[Unset, int] = UNSET
    last_verse_id: Union[Unset, int] = UNSET
    verses_count: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        verse_mapping = self.verse_mapping.to_dict()

        id = self.id

        juz_number = self.juz_number

        first_verse_id = self.first_verse_id

        last_verse_id = self.last_verse_id

        verses_count = self.verses_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "verse_mapping": verse_mapping,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if juz_number is not UNSET:
            field_dict["juz_number"] = juz_number
        if first_verse_id is not UNSET:
            field_dict["first_verse_id"] = first_verse_id
        if last_verse_id is not UNSET:
            field_dict["last_verse_id"] = last_verse_id
        if verses_count is not UNSET:
            field_dict["verses_count"] = verses_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.juz_verse_mapping import JuzVerseMapping

        d = dict(src_dict)
        verse_mapping = JuzVerseMapping.from_dict(d.pop("verse_mapping"))

        id = d.pop("id", UNSET)

        juz_number = d.pop("juz_number", UNSET)

        first_verse_id = d.pop("first_verse_id", UNSET)

        last_verse_id = d.pop("last_verse_id", UNSET)

        verses_count = d.pop("verses_count", UNSET)

        juz = cls(
            verse_mapping=verse_mapping,
            id=id,
            juz_number=juz_number,
            first_verse_id=first_verse_id,
            last_verse_id=last_verse_id,
            verses_count=verses_count,
        )

        juz.additional_properties = d
        return juz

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
