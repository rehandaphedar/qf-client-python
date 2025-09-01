from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_v1_groups_response_200_data_groups_item import (
        GetV1GroupsResponse200DataGroupsItem,
    )
    from ..models.get_v1_groups_response_200_data_pages_item import (
        GetV1GroupsResponse200DataPagesItem,
    )


T = TypeVar("T", bound="GetV1GroupsResponse200Data")


@_attrs_define
class GetV1GroupsResponse200Data:
    """
    Attributes:
        pages (Union[Unset, list['GetV1GroupsResponse200DataPagesItem']]): List of user pages.
        groups (Union[Unset, list['GetV1GroupsResponse200DataGroupsItem']]): List of user groups.
    """

    pages: Union[Unset, list["GetV1GroupsResponse200DataPagesItem"]] = UNSET
    groups: Union[Unset, list["GetV1GroupsResponse200DataGroupsItem"]] = UNSET

    def to_dict(self) -> dict[str, Any]:
        pages: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.pages, Unset):
            pages = []
            for pages_item_data in self.pages:
                pages_item = pages_item_data.to_dict()
                pages.append(pages_item)

        groups: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.groups, Unset):
            groups = []
            for groups_item_data in self.groups:
                groups_item = groups_item_data.to_dict()
                groups.append(groups_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if pages is not UNSET:
            field_dict["pages"] = pages
        if groups is not UNSET:
            field_dict["groups"] = groups

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_groups_response_200_data_groups_item import (
            GetV1GroupsResponse200DataGroupsItem,
        )
        from ..models.get_v1_groups_response_200_data_pages_item import (
            GetV1GroupsResponse200DataPagesItem,
        )

        d = dict(src_dict)
        pages = []
        _pages = d.pop("pages", UNSET)
        for pages_item_data in _pages or []:
            pages_item = GetV1GroupsResponse200DataPagesItem.from_dict(pages_item_data)

            pages.append(pages_item)

        groups = []
        _groups = d.pop("groups", UNSET)
        for groups_item_data in _groups or []:
            groups_item = GetV1GroupsResponse200DataGroupsItem.from_dict(
                groups_item_data
            )

            groups.append(groups_item)

        get_v1_groups_response_200_data = cls(
            pages=pages,
            groups=groups,
        )

        return get_v1_groups_response_200_data
