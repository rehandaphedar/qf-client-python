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
    from ..models.tafsir_response_200_meta import TafsirResponse200Meta
    from ..models.tafsir_response_200_tafsir import TafsirResponse200Tafsir


T = TypeVar("T", bound="TafsirResponse200")


@_attrs_define
class TafsirResponse200:
    """
    Attributes:
        tafsirs (list['TafsirResponse200Tafsir']):
        meta (Union[Unset, TafsirResponse200Meta]):
    """

    tafsirs: list["TafsirResponse200Tafsir"]
    meta: Union[Unset, "TafsirResponse200Meta"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tafsirs = []
        for tafsirs_item_data in self.tafsirs:
            tafsirs_item = tafsirs_item_data.to_dict()
            tafsirs.append(tafsirs_item)

        meta: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.meta, Unset):
            meta = self.meta.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tafsirs": tafsirs,
            }
        )
        if meta is not UNSET:
            field_dict["meta"] = meta

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tafsir_response_200_meta import TafsirResponse200Meta
        from ..models.tafsir_response_200_tafsir import TafsirResponse200Tafsir

        d = dict(src_dict)
        tafsirs = []
        _tafsirs = d.pop("tafsirs")
        for tafsirs_item_data in _tafsirs:
            tafsirs_item = TafsirResponse200Tafsir.from_dict(tafsirs_item_data)

            tafsirs.append(tafsirs_item)

        _meta = d.pop("meta", UNSET)
        meta: Union[Unset, TafsirResponse200Meta]
        if isinstance(_meta, Unset):
            meta = UNSET
        else:
            meta = TafsirResponse200Meta.from_dict(_meta)

        tafsir_response_200 = cls(
            tafsirs=tafsirs,
            meta=meta,
        )

        tafsir_response_200.additional_properties = d
        return tafsir_response_200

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
