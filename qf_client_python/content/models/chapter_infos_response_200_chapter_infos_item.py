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
    from ..models.chapter_infos_response_200_chapter_infos_item_translated_name import (
        ChapterInfosResponse200ChapterInfosItemTranslatedName,
    )


T = TypeVar("T", bound="ChapterInfosResponse200ChapterInfosItem")


@_attrs_define
class ChapterInfosResponse200ChapterInfosItem:
    """
    Attributes:
        id (Union[Unset, int]):
        name (Union[Unset, str]):
        author_name (Union[Unset, str]):
        language_name (Union[Unset, str]):
        translated_name (Union[Unset, ChapterInfosResponse200ChapterInfosItemTranslatedName]):
    """

    id: Union[Unset, int] = UNSET
    name: Union[Unset, str] = UNSET
    author_name: Union[Unset, str] = UNSET
    language_name: Union[Unset, str] = UNSET
    translated_name: Union[
        Unset, "ChapterInfosResponse200ChapterInfosItemTranslatedName"
    ] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        author_name = self.author_name

        language_name = self.language_name

        translated_name: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.translated_name, Unset):
            translated_name = self.translated_name.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if author_name is not UNSET:
            field_dict["author_name"] = author_name
        if language_name is not UNSET:
            field_dict["language_name"] = language_name
        if translated_name is not UNSET:
            field_dict["translated_name"] = translated_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chapter_infos_response_200_chapter_infos_item_translated_name import (
            ChapterInfosResponse200ChapterInfosItemTranslatedName,
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        author_name = d.pop("author_name", UNSET)

        language_name = d.pop("language_name", UNSET)

        _translated_name = d.pop("translated_name", UNSET)
        translated_name: Union[
            Unset, ChapterInfosResponse200ChapterInfosItemTranslatedName
        ]
        if isinstance(_translated_name, Unset):
            translated_name = UNSET
        else:
            translated_name = (
                ChapterInfosResponse200ChapterInfosItemTranslatedName.from_dict(
                    _translated_name
                )
            )

        chapter_infos_response_200_chapter_infos_item = cls(
            id=id,
            name=name,
            author_name=author_name,
            language_name=language_name,
            translated_name=translated_name,
        )

        chapter_infos_response_200_chapter_infos_item.additional_properties = d
        return chapter_infos_response_200_chapter_infos_item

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
