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
    from ..models.quran_verses_uthmani_tajweed_response_200_verses_item import (
        QuranVersesUthmaniTajweedResponse200VersesItem,
    )


T = TypeVar("T", bound="QuranVersesUthmaniTajweedResponse200")


@_attrs_define
class QuranVersesUthmaniTajweedResponse200:
    """
    Attributes:
        verses (Union[Unset, list['QuranVersesUthmaniTajweedResponse200VersesItem']]):
    """

    verses: Union[Unset, list["QuranVersesUthmaniTajweedResponse200VersesItem"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        verses: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.verses, Unset):
            verses = []
            for verses_item_data in self.verses:
                verses_item = verses_item_data.to_dict()
                verses.append(verses_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if verses is not UNSET:
            field_dict["verses"] = verses

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.quran_verses_uthmani_tajweed_response_200_verses_item import (
            QuranVersesUthmaniTajweedResponse200VersesItem,
        )

        d = dict(src_dict)
        verses = []
        _verses = d.pop("verses", UNSET)
        for verses_item_data in _verses or []:
            verses_item = QuranVersesUthmaniTajweedResponse200VersesItem.from_dict(
                verses_item_data
            )

            verses.append(verses_item)

        quran_verses_uthmani_tajweed_response_200 = cls(
            verses=verses,
        )

        quran_verses_uthmani_tajweed_response_200.additional_properties = d
        return quran_verses_uthmani_tajweed_response_200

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
