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
    from ..models.chapter_reciters_response_200_chapter_reciters import (
        ChapterRecitersResponse200ChapterReciters,
    )


T = TypeVar("T", bound="ChapterRecitersResponse200")


@_attrs_define
class ChapterRecitersResponse200:
    """
    Attributes:
        reciters (Union[Unset, list['ChapterRecitersResponse200ChapterReciters']]):
    """

    reciters: Union[Unset, list["ChapterRecitersResponse200ChapterReciters"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reciters: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.reciters, Unset):
            reciters = []
            for reciters_item_data in self.reciters:
                reciters_item = reciters_item_data.to_dict()
                reciters.append(reciters_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reciters is not UNSET:
            field_dict["reciters"] = reciters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chapter_reciters_response_200_chapter_reciters import (
            ChapterRecitersResponse200ChapterReciters,
        )

        d = dict(src_dict)
        reciters = []
        _reciters = d.pop("reciters", UNSET)
        for reciters_item_data in _reciters or []:
            reciters_item = ChapterRecitersResponse200ChapterReciters.from_dict(
                reciters_item_data
            )

            reciters.append(reciters_item)

        chapter_reciters_response_200 = cls(
            reciters=reciters,
        )

        chapter_reciters_response_200.additional_properties = d
        return chapter_reciters_response_200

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
