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
    from ..models.tafsirs_response_200_resource import TafsirsResponse200Resource


T = TypeVar("T", bound="TafsirsResponse200")


@_attrs_define
class TafsirsResponse200:
    """
    Attributes:
        tafsirs (Union[Unset, list['TafsirsResponse200Resource']]):
    """

    tafsirs: Union[Unset, list["TafsirsResponse200Resource"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tafsirs: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.tafsirs, Unset):
            tafsirs = []
            for tafsirs_item_data in self.tafsirs:
                tafsirs_item = tafsirs_item_data.to_dict()
                tafsirs.append(tafsirs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tafsirs is not UNSET:
            field_dict["tafsirs"] = tafsirs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tafsirs_response_200_resource import TafsirsResponse200Resource

        d = dict(src_dict)
        tafsirs = []
        _tafsirs = d.pop("tafsirs", UNSET)
        for tafsirs_item_data in _tafsirs or []:
            tafsirs_item = TafsirsResponse200Resource.from_dict(tafsirs_item_data)

            tafsirs.append(tafsirs_item)

        tafsirs_response_200 = cls(
            tafsirs=tafsirs,
        )

        tafsirs_response_200.additional_properties = d
        return tafsirs_response_200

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
