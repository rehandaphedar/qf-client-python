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
    from ..models.chapter_infos_response_200_chapter_infos_item import (
        ChapterInfosResponse200ChapterInfosItem,
    )


T = TypeVar("T", bound="ChapterInfosResponse200")


@_attrs_define
class ChapterInfosResponse200:
    """
    Attributes:
        chapter_infos (Union[Unset, list['ChapterInfosResponse200ChapterInfosItem']]):
    """

    chapter_infos: Union[Unset, list["ChapterInfosResponse200ChapterInfosItem"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chapter_infos: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.chapter_infos, Unset):
            chapter_infos = []
            for chapter_infos_item_data in self.chapter_infos:
                chapter_infos_item = chapter_infos_item_data.to_dict()
                chapter_infos.append(chapter_infos_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if chapter_infos is not UNSET:
            field_dict["chapter_infos"] = chapter_infos

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chapter_infos_response_200_chapter_infos_item import (
            ChapterInfosResponse200ChapterInfosItem,
        )

        d = dict(src_dict)
        chapter_infos = []
        _chapter_infos = d.pop("chapter_infos", UNSET)
        for chapter_infos_item_data in _chapter_infos or []:
            chapter_infos_item = ChapterInfosResponse200ChapterInfosItem.from_dict(
                chapter_infos_item_data
            )

            chapter_infos.append(chapter_infos_item)

        chapter_infos_response_200 = cls(
            chapter_infos=chapter_infos,
        )

        chapter_infos_response_200.additional_properties = d
        return chapter_infos_response_200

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
