from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetV1StreaksCurrentStreakDaysResponse200DataItem")


@_attrs_define
class GetV1StreaksCurrentStreakDaysResponse200DataItem:
    """
    Attributes:
        days (int): The number of days the current streak is active for. Example: 5.
    """

    days: int

    def to_dict(self) -> dict[str, Any]:
        days = self.days

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "days": days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        days = d.pop("days")

        get_v1_streaks_current_streak_days_response_200_data_item = cls(
            days=days,
        )

        return get_v1_streaks_current_streak_days_response_200_data_item
