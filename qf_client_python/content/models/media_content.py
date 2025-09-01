from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MediaContent")


@_attrs_define
class MediaContent:
    """
    Example:
        {'url': 'https://www.youtube.com/embed/JyLuLv2hrAo?autoplay=1', 'embed_text': '<iframe src="//www.youtube.com/em
            bed/JyLuLv2hrAo?enablejsapi=1&wmode=transparent&iv_load_policy=3&origin=https%3A%2F%2Fquran.com&rel=0&autohide=1
            &autoplay=1" frameborder="0" allowfullscreen="allowfullscreen"></iframe>', 'provider': 'YouTube', 'author_name':
            'Bayyinah'}

    Attributes:
        url (Union[Unset, str]):
        embed_text (Union[Unset, str]):
        provider (Union[Unset, str]):
        author_name (Union[Unset, str]):
    """

    url: Union[Unset, str] = UNSET
    embed_text: Union[Unset, str] = UNSET
    provider: Union[Unset, str] = UNSET
    author_name: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        embed_text = self.embed_text

        provider = self.provider

        author_name = self.author_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if url is not UNSET:
            field_dict["url"] = url
        if embed_text is not UNSET:
            field_dict["embed_text"] = embed_text
        if provider is not UNSET:
            field_dict["provider"] = provider
        if author_name is not UNSET:
            field_dict["author_name"] = author_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url", UNSET)

        embed_text = d.pop("embed_text", UNSET)

        provider = d.pop("provider", UNSET)

        author_name = d.pop("author_name", UNSET)

        media_content = cls(
            url=url,
            embed_text=embed_text,
            provider=provider,
            author_name=author_name,
        )

        media_content.additional_properties = d
        return media_content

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
