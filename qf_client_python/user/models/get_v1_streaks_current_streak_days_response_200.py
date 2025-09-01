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
    from ..models.get_v1_streaks_current_streak_days_response_200_data_item import (
        GetV1StreaksCurrentStreakDaysResponse200DataItem,
    )


T = TypeVar("T", bound="GetV1StreaksCurrentStreakDaysResponse200")


@_attrs_define
class GetV1StreaksCurrentStreakDaysResponse200:
    """
    Attributes:
        success (Union[Unset, bool]):  Example: True.
        data (Union[Unset, list['GetV1StreaksCurrentStreakDaysResponse200DataItem']]):
    """

    success: Union[Unset, bool] = UNSET
    data: Union[Unset, list["GetV1StreaksCurrentStreakDaysResponse200DataItem"]] = UNSET

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        data: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if success is not UNSET:
            field_dict["success"] = success
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_streaks_current_streak_days_response_200_data_item import (
            GetV1StreaksCurrentStreakDaysResponse200DataItem,
        )

        d = dict(src_dict)
        success = d.pop("success", UNSET)

        data = []
        _data = d.pop("data", UNSET)
        for data_item_data in _data or []:
            data_item = GetV1StreaksCurrentStreakDaysResponse200DataItem.from_dict(
                data_item_data
            )

            data.append(data_item)

        get_v1_streaks_current_streak_days_response_200 = cls(
            success=success,
            data=data,
        )

        return get_v1_streaks_current_streak_days_response_200
